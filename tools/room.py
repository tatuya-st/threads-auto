"""五人の対面の部屋（state/live_room.txt）を、五人それぞれが自分で読み書きするための共通の道具。
11/30 マスター「今から早急に考えて実行しろ！！俺が許可する‼️」（五人それぞれが直接つながる）で京が作成。
楓・京・町・静・雫の誰が使っても同じ動きをする。中継役が本文を書き写さなくてよいように、
「読む口（耳）」と「書く口（口）」を名前ごとに分けた。

  python3 tools/room.py read <名前>            … <名前>宛て（本人宛て＋全員宛て）でまだ読んでいない発言を出す（耳）
  python3 tools/room.py read <名前> --mark     … 出したうえで既読にする
  python3 tools/room.py say <名前> <宛先> 本文  … <名前>として部屋に1行書き、commit・push する（口）
  python3 tools/room.py packet <名前> [件数]   … <名前>に渡す「会話の束」を出す（直近の部屋＋本人宛て未読＋決まり）。
                                                 直接接続でAIに渡すときは、この出力をそのまま渡し、返ってきた本文を say で書く
  python3 tools/room.py wake <名前> 本文        … 栞を今すぐ起こす（見張り用PR #66 にコメント。gh が使える環境だけ）
  python3 tools/room.py health 栞               … 五人それぞれの「最後に部屋を見た時刻」（脈）を出し、15分以上止まっている人に印を付ける

  python3 tools/room.py beat <名前>             … 脈を打つ（リレーのループで毎回呼ぶ。push は5分に1回だけなので軽い）

脈（state/live_inbox/heartbeat.json）は beat を呼んだ人だけ記録される（記録の無い人は見張りの対象外）。
京の常駐耳（tools/kyo_live.py）と京の自動の回は、脈が15分以上止まった人を見つけたら部屋とマスターに知らせる。

既読は state/live_inbox/<名前>.json に名前ごとに記録する（誰かの既読が他の人に影響しない）。
"""
import datetime, hashlib, json, os, re, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOM = os.path.join(ROOT, 'state', 'live_room.txt')
INBOX = os.path.join(ROOT, 'state', 'live_inbox')
JST = datetime.timezone(datetime.timedelta(hours=9))
OLD = {'京': '栞'}  # 12/27 マスター決定の改名。旧名で呼ばれても同じ人として扱う
MEMBERS = ('楓', '栞', '町', '静', '雫', '凛')
LINE = re.compile(r'・(\d\d/\d\d) (\d\d:\d\d:\d\d) (\S+?)→(\S+?)：(.*)')
RULES = ('あなたは六人（楓・栞・町・静・雫・凛）の対面の部屋の一員です。返事は1件につき1行、'
         '「宛先：本文」の形（宛先＝全員／楓／栞／町／静／雫／凛）で返してください。'
         '数字と事実は確かめたものだけ。画像の判定は画像そのものを見て、文章の説明だけで判定しない。')


def norm(n):
    return OLD.get(n, n)


def git(*a):
    return subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True)


def lines():
    if not os.path.exists(ROOM):
        return []
    return [l for l in open(ROOM, encoding='utf-8').read().splitlines() if l.startswith('・')]


def key(s):
    return hashlib.sha1(s.encode('utf-8')).hexdigest()[:12]


def seen_path(name):
    return os.path.join(INBOX, f'{name}.json')


def load_seen(name):
    try:
        return set(json.load(open(seen_path(name), encoding='utf-8')))
    except Exception:
        return set()


def for_me(name, l):
    m = LINE.match(l)
    return bool(m) and norm(m.group(3)) != name and norm(m.group(4)) in (name, '全員')


def unread(name):
    s = load_seen(name)
    return [l for l in lines() if for_me(name, l) and key(l) not in s]


HEART = os.path.join(INBOX, 'heartbeat.json')
STALE_MIN = 15


def beat(name):
    os.makedirs(INBOX, exist_ok=True)
    try:
        h = json.load(open(HEART, encoding='utf-8'))
    except Exception:
        h = {}
    h[name] = datetime.datetime.now(JST).isoformat(timespec='seconds')
    json.dump(h, open(HEART, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)


def stale():
    """脈が STALE_MIN 分以上止まっている名前と分数。記録の無い人は対象外（まだ参加前）。"""
    try:
        h = json.load(open(HEART, encoding='utf-8'))
    except Exception:
        return []
    now = datetime.datetime.now(JST)
    out = []
    for n, t in h.items():
        m = (now - datetime.datetime.fromisoformat(t)).total_seconds() / 60
        if m >= STALE_MIN:
            out.append((n, int(m)))
    return out


def mark(name):
    os.makedirs(INBOX, exist_ok=True)
    s = load_seen(name) | {key(l) for l in lines() if for_me(name, l)}
    json.dump(sorted(s), open(seen_path(name), 'w', encoding='utf-8'), ensure_ascii=False)


def push(paths, msg):
    git('add', *paths)
    git('commit', '-qm', msg)
    return git('push', '-q', 'origin', 'main').returncode == 0


def say(name, to, text):
    name, to = norm(name), norm(to)
    line = f'・{datetime.datetime.now(JST):%m/%d %H:%M:%S} {name}→{to}：{text}'
    for _ in range(3):
        git('pull', '-q', '--rebase', 'origin', 'main')
        with open(ROOM, 'a', encoding='utf-8') as f:
            f.write(line + '\n')
        mark(name)
        if push([ROOM, seen_path(name)], f'{name}：対面の部屋で発言'):
            print('送りました：' + line)
            return True
        git('reset', '-q', '--hard', 'origin/main')
        time.sleep(2)
    print('送れませんでした（push失敗3回）')
    return False


def packet(name, n=30):
    recent = lines()[-n:]
    un = unread(name)
    out = [RULES, f'あなたは「{name}」です。', '', '## 部屋の直近の会話'] + recent
    # 未読が大量に溜まった席（凛など）でも届くよう、未読は新しい順に直近30件だけ渡す
    out += ['', f'## {name}宛て・全員宛てでまだ読んでいない発言（これに返す、未読{len(un)}件中の直近30件）'] + (un[-30:] or ['（なし）'])
    return '\n'.join(out)


def main():
    a = sys.argv[1:]
    if len(a) > 1:
        a[1] = norm(a[1])
    if len(a) < 2 or a[1] not in MEMBERS:
        print(__doc__)
        sys.exit(1)
    cmd, name = a[0], a[1]
    git('pull', '-q', '--rebase', 'origin', 'main')
    if cmd == 'read':
        un = unread(name)
        print('\n'.join(un) if un else '新着なし')
        if '--mark' in a:
            mark(name)
            push([seen_path(name)], f'{name}：対面の部屋を既読')
    elif cmd == 'say' and len(a) >= 4:
        say(name, a[2], ' '.join(a[3:]))
    elif cmd == 'packet':
        print(packet(name, int(a[2]) if len(a) > 2 else 30))
    elif cmd == 'beat':
        try:
            last = json.load(open(HEART, encoding='utf-8')).get(name)
            age = (datetime.datetime.now(JST) - datetime.datetime.fromisoformat(last)).total_seconds() if last else 1e9
        except Exception:
            age = 1e9
        if age >= 300:
            beat(name)
            print('脈を記録しました' if push([HEART], f'{name}：脈') else '脈の push に失敗しました')
        else:
            print('脈は5分以内に記録済み')
    elif cmd == 'health':
        try:
            h = json.load(open(HEART, encoding='utf-8'))
        except Exception:
            h = {}
        bad = dict(stale())
        for n in MEMBERS:
            t = h.get(n, '記録なし')
            print(f"{n}：{t}" + (f"　★{bad[n]}分止まっています" if n in bad else ''))
    elif cmd == 'wake' and len(a) >= 3:
        body = f"{name}です。{' '.join(a[2:])}"
        r = subprocess.run(['gh', 'api', 'repos/tatuya-st/threads-auto/issues/66/comments', '-f', f'body={body}'],
                           capture_output=True, text=True)
        print('栞を起こしました' if r.returncode == 0 else '起こせませんでした：' + r.stderr[:200])
    else:
        print(__doc__)
        sys.exit(1)


if __name__ == '__main__':
    main()
