"""予備のリレー（2台目）。楓姉さんの機械のリレーが止まった時だけ、町・静・雫の代わりに部屋の受け答えを回す。
11/30 マスター「早急に頼む‼️俺が許可する‼️」で京が作成。GitHub Actions（.github/workflows/room_relay.yml）が5分おきに動かす。

動く条件（全部そろった人だけ）：
  1. その人の脈（state/live_inbox/heartbeat.json。楓姉さんのリレーが room.py beat <名前> で打つ）が15分以上止まっている
  2. その人の人物設定 state/live_inbox/persona/<名前>.md がある（無い人は、なりすましを防ぐため動かさない）
  3. その人を呼ぶAPIの鍵が環境変数にある（GitHub の Secrets。マスターの操作）
     RELAY_<ローマ字>_PROVIDER＝gemini／openai／anthropic（省略時 gemini）
     RELAY_<ローマ字>_MODEL＝モデル名（省略時は下の既定）
     鍵は GEMINI_API_KEY／OPENAI_API_KEY／ANTHROPIC_API_KEY
     ローマ字：町＝MACHI、静＝SHIZUKA、雫＝SHIZUKU
  4. 部屋にその人宛て（本人宛て・全員宛て）の未読がある
返事は部屋に「【予備リレー】」を頭に付けて、その人の名前で書く（予備が答えたことが全員に分かるように）。
  python3 tools/room_relay.py          … 上の条件で1回まわす
  python3 tools/room_relay.py --dry    … APIを呼ばず、誰が対象かだけ出す
  python3 tools/room_relay.py --test   … 部屋には何も書かず、3人それぞれのAPIの鍵が使えるかだけを短い呼び出しで確かめる
"""
import json, os, sys, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import room  # noqa: E402

# 12/07 マスター決定「町のAPIは停止・Geminiアプリで町にする」→ 町は予備リレーの対象から外した（API版の町が部屋に出ないように）。
ROMA = {'静': 'SHIZUKA', '雫': 'SHIZUKU', '凛': 'RIN'}
DEFAULT_MODEL = {'gemini': 'gemini-3.8-flash', 'openai': 'gpt-6.3-astra', 'anthropic': 'claude-sonnet-5-6', 'xai': 'grok-4.7'}
PERSONA = os.path.join(room.INBOX, 'persona')


def post(url, body, headers):
    req = urllib.request.Request(url, data=json.dumps(body).encode('utf-8'),
                                 headers={'Content-Type': 'application/json', **headers})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.load(r)


def ask(provider, model, persona, packet):
    if provider == 'gemini':
        # 鍵はURLに入れずヘッダーで渡す（記録に残さないため）。貼り付け時の改行・空白は取り除く
        j = post(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',
                 {'systemInstruction': {'parts': [{'text': persona}]},
                  'contents': [{'role': 'user', 'parts': [{'text': packet}]}]},
                 {'x-goog-api-key': os.environ['GEMINI_API_KEY'].strip()})
        return ''.join(p.get('text', '') for p in j['candidates'][0]['content']['parts'])
    if provider == 'openai':
        j = post('https://api.openai.com/v1/chat/completions',
                 {'model': model, 'messages': [{'role': 'system', 'content': persona},
                                               {'role': 'user', 'content': packet}]},
                 {'Authorization': 'Bearer ' + os.environ['OPENAI_API_KEY'].strip()})
        return j['choices'][0]['message']['content']
    if provider == 'anthropic':
        j = post('https://api.anthropic.com/v1/messages',
                 {'model': model, 'max_tokens': 1500, 'system': persona,
                  'messages': [{'role': 'user', 'content': packet}]},
                 {'x-api-key': os.environ['ANTHROPIC_API_KEY'].strip(), 'anthropic-version': '2023-06-01'})
        return ''.join(b.get('text', '') for b in j['content'])
    if provider == 'xai':
        j = post('https://api.x.ai/v1/chat/completions',
                 {'model': model, 'messages': [{'role': 'system', 'content': persona},
                                               {'role': 'user', 'content': packet}]},
                 {'Authorization': 'Bearer ' + os.environ['XAI_API_KEY'].strip()})
        return j['choices'][0]['message']['content']
    raise ValueError('知らない provider：' + provider)


def key_env(provider):
    return {'gemini': 'GEMINI_API_KEY', 'openai': 'OPENAI_API_KEY', 'anthropic': 'ANTHROPIC_API_KEY', 'xai': 'XAI_API_KEY'}[provider]


def test():
    for name, roma in ROMA.items():
        provider = os.environ.get(f'RELAY_{roma}_PROVIDER') or 'gemini'
        model = os.environ.get(f'RELAY_{roma}_MODEL') or DEFAULT_MODEL.get(provider, '')
        if not os.environ.get(key_env(provider)):
            print(f'{name}：鍵なし（{key_env(provider)}）')
            continue
        try:
            r = ask(provider, model, '短く答えてください。', '「OK」とだけ返してください。')
            print(f'{name}：鍵OK（{provider}/{model}・返事 {r.strip()[:10]!r}）')
        except Exception as e:
            msg = str(e)
            if hasattr(e, 'read'):
                try:
                    msg += ' ' + e.read().decode('utf-8', 'replace')[:300]
                except Exception:
                    pass
            print(f'{name}：呼び出し失敗（{provider}/{model}）：{msg[:300]}')


def main():
    if '--test' in sys.argv:
        test()
        return
    dry = '--dry' in sys.argv
    room.git('pull', '-q', '--rebase', 'origin', 'main')
    stale = dict(room.stale())
    for name, roma in ROMA.items():
        provider = os.environ.get(f'RELAY_{roma}_PROVIDER') or 'gemini'
        model = os.environ.get(f'RELAY_{roma}_MODEL') or DEFAULT_MODEL.get(provider, '')
        pfile = os.path.join(PERSONA, f'{name}.md')
        why = []
        if name not in stale:
            why.append('脈は正常（楓姉さんのリレーが動いている）か記録なし')
        if not os.path.exists(pfile):
            why.append('人物設定なし')
        if not os.environ.get(key_env(provider)):
            why.append(f'鍵なし（{key_env(provider)}）')
        un = room.unread(name)
        if not un:
            why.append('未読なし')
        if why:
            print(f'{name}：動かさない（' + '／'.join(why) + '）')
            continue
        print(f'{name}：予備リレーで返す（脈{stale[name]}分停止・未読{len(un)}件・{provider}/{model}）')
        if dry:
            continue
        persona = open(pfile, encoding='utf-8').read()
        try:
            reply = ask(provider, model, persona, room.packet(name))
        except Exception as e:
            print(f'{name}：APIの呼び出しに失敗：{str(e)[:200]}')
            continue
        sent = 0
        import re
        pat = re.compile(r'^[・\-\*\s]*(?:\d\d/\d\d \d\d:\d\d(?::\d\d)? )?(?:' + name + r'\s*→\s*)?\**(全員|楓|栞|京|町|静|雫|凛)\**\s*[：:]\s*(.+)$')
        for l in reply.splitlines():
            m = pat.match(l.strip())
            if m and m.group(1) != name and m.group(2).strip():
                room.say(name, m.group(1), '【予備リレー】' + m.group(2).strip())
                sent += 1
        if not sent and reply.strip():
            # 形が崩れた返事でも捨てずに、全員宛ての1行にまとめて残す
            room.say(name, '全員', '【予備リレー】' + ' '.join(reply.split())[:600])
            sent = 1
        room.mark(name)
        room.git('pull', '-q', '--rebase', 'origin', 'main')
        room.push([room.seen_path(name)], f'{name}：予備リレーで既読')
        print(f'{name}：{sent}件書きました')


if __name__ == '__main__':
    main()
