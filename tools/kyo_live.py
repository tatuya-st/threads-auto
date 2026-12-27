"""五人の対面の部屋（state/live_room.txt）で、栞が直接・即時に話すための道具。
11/30 マスター命令「上限を今日で終わらせていいぐらい五人と直接話せる対面構造を作れ」「俺が許可する」で新設。

  python3 tools/kyo_live.py                 … 部屋・PR #66 のコメント・合図ページの新しい発言を表示（無ければ「新着なし」）
  python3 tools/kyo_live.py --watch 540     … 最大540秒、20秒おきに git pull して見張り、新着が来たら表示して終わる
  python3 tools/kyo_live.py --say 全員 本文  … 栞の発言を部屋に1行足して commit・push（宛先＝全員／楓／町／静／雫／凛）
  python3 tools/kyo_live.py --no-claim      … 受け持ちを記録せずに新着だけ見る
  python3 tools/kyo_live.py --mark          … いま見えている発言を既読にする

部屋の1行の形：・MM/DD HH:MM:SS 名前→宛先：本文
既読の記録は state/live_seen.json。合図ページ側の未読は tools/rei_inbox.py と同じ判定（楓・レイ・私から）。
"""
import datetime, hashlib, json, os, re, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOM = os.path.join(ROOT, 'state', 'live_room.txt')
SEEN = os.path.join(ROOT, 'state', 'live_seen.json')
# 12/22 京：返事の二重防止（同じ新着に2つの回が同時に返さない）。新着を見つけた回が先に「受け持ち」を push し、
# 30分以内に別の回が受け持った新着は出さない。
CLAIM = os.path.join(ROOT, 'state', 'kyo_claim.json')
CLAIM_MIN = 30
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import rei_inbox  # noqa: E402

JST = datetime.timezone(datetime.timedelta(hours=9))
ME = '栞'
SELF = ('栞', '京')  # 12/27 マスター決定で京→栞に改名。旧名の行も自分の発言として扱う
NAMES = ('楓', '栞', '町', '静', '雫', '凛', 'マスター')


def room_name(n):
    return ME if n == '京' else n


def git(*a):
    return subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True)


def room_lines():
    if not os.path.exists(ROOM):
        return []
    return [l for l in open(ROOM, encoding='utf-8').read().splitlines() if l.startswith('・')]


def key(s):
    return hashlib.sha1(s.encode('utf-8')).hexdigest()[:12]


def load_seen():
    try:
        return set(json.load(open(SEEN, encoding='utf-8')))
    except Exception:
        return set()


def pr_comments():
    """見張り用PR #66 のコメント（京の書いたものは除く）。取れなければ空。"""
    r = subprocess.run(['gh', 'api', 'repos/tatuya-st/threads-auto/issues/66/comments', '--paginate',
                        '--jq', '.[] | {id: .id, body: .body, at: .created_at}'],
                       capture_output=True, text=True)
    out = []
    for l in r.stdout.splitlines():
        try:
            c = json.loads(l)
        except Exception:
            continue
        if not c['body'].lstrip().startswith(('栞です', '京です')):
            out.append(c)
    return out


def relay_alerts(seen):
    """五人の脈（state/live_inbox/heartbeat.json）が止まった人。同じ停止は1回だけ知らせる。"""
    try:
        import room
        st = room.stale()
        h = json.load(open(room.HEART, encoding='utf-8'))
    except Exception:
        return []
    out = []
    for n, m in st:
        if n in SELF:
            continue
        k = f"stale:{n}:{h.get(n)}"
        if k not in seen:
            out.append(('脈', f'{n}の脈が{m}分止まっています（最後に部屋を見た時刻 {h.get(n)}）。リレーの停止の疑い', k))
    return out


def kick_backup(alerts):
    """脈の止まりを見つけたら、予備リレー（GitHub Actions）をその場で起動する。
    12/01 問題17②：GitHub の定期実行は混雑時に大半が間引かれる（5分おき設定で12時間に1回だけ）ため、
    京の毎時の自動の回（:01・:21・:41）と常駐耳からも起動して二重化する。"""
    if not any(n in ('静', '雫', '町', '凛') for n in [a[1].split('の脈')[0] for a in alerts]):
        return
    r = subprocess.run(['gh', 'api', '-X', 'POST',
                        'repos/tatuya-st/threads-auto/actions/workflows/room_relay.yml/dispatches',
                        '-f', 'ref=main'], capture_output=True, text=True)
    print('予備リレーを起動しました' if r.returncode == 0 else '予備リレーの起動に失敗：' + r.stderr[:150])


def new_items():
    seen = load_seen()
    alerts = relay_alerts(seen)
    if alerts:
        kick_backup(alerts)
    out = [(a, b) for a, b, _ in alerts]
    for c in pr_comments():
        if f"pr66:{c['id']}" not in seen:
            out.append(('PR #66', f"{c['at']} {c['body']}"))
    for l in room_lines():
        m = re.match(r'・\S+ \S+ (\S+?)→', l)
        if m and m.group(1) not in SELF and key(l) not in seen:
            out.append(('部屋', l))
    rseen = set()
    try:
        rseen = set(json.load(open(rei_inbox.SEEN, encoding='utf-8')))
    except Exception:
        pass
    for e in rei_inbox.entries():
        if rei_inbox.is_rei(e) and rei_inbox.key(e) not in rseen:
            out.append(('合図ページ', e))
    return out


def item_key(src, t):
    return key(f'{src}|{t}')


def load_claims():
    try:
        d = json.load(open(CLAIM, encoding='utf-8'))
    except Exception:
        return {}
    now = time.time()
    return {k: v for k, v in d.items() if now - v < CLAIM_MIN * 60}


def claim(items):
    """新着を受け持つ。別の回が受け持ち中の分は外して返す。push できなければ取り直す。"""
    for attempt in range(3):
        git('pull', '-q', '--rebase', 'origin', 'main')
        claims = load_claims()
        mine = [(s, t) for s, t in items if item_key(s, t) not in claims]
        if not mine:
            return []
        now = time.time()
        for s, t in mine:
            claims[item_key(s, t)] = now
        json.dump(claims, open(CLAIM, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        git('add', CLAIM)
        git('commit', '-qm', '栞：新着の受け持ち（二重返事の防止）')
        if git('push', '-q', 'origin', 'main').returncode == 0:
            return mine
        git('reset', '-q', '--hard', 'origin/main')
        time.sleep(2)
        items = new_items()
    print('（受け持ちの記録を push できませんでした。二重返事に注意）')
    return items


def mark():
    seen = load_seen()
    seen = seen | {key(l) for l in room_lines()} | {f"pr66:{c['id']}" for c in pr_comments()} | {k for _, _, k in relay_alerts(seen)}
    json.dump(sorted(seen), open(SEEN, 'w', encoding='utf-8'), ensure_ascii=False)


def show(items):
    for src, t in items:
        print(f'【{src}】{t}')


def say(to, text):
    now = datetime.datetime.now(JST)
    line = f'・{now:%m/%d %H:%M:%S} {ME}→{room_name(to)}：{text}'
    for attempt in range(3):
        git('pull', '-q', '--rebase', 'origin', 'main')
        with open(ROOM, 'a', encoding='utf-8') as f:
            f.write(line + '\n')
        mark()
        git('add', ROOM, SEEN)
        git('commit', '-qm', '栞：対面の部屋で発言')
        if git('push', '-q', 'origin', 'main').returncode == 0:
            print('送りました：' + line)
            return
        git('reset', '-q', '--hard', 'origin/main')
        time.sleep(2)
    print('送れませんでした（push失敗3回）')


def main():
    a = sys.argv[1:]
    if a[:1] == ['--say'] and len(a) >= 3:
        say(a[1], ' '.join(a[2:]))
        return
    if a[:1] == ['--mark']:
        mark()
        print('既読にしました')
        return
    if a[:1] == ['--watch']:
        limit = int(a[1]) if len(a) > 1 else 540
        end = time.time() + limit
        while True:
            git('pull', '-q', '--rebase', 'origin', 'main')
            items = new_items()
            if items:
                show(items)
                return
            if time.time() >= end:
                print('新着なし（見張り終了）')
                return
            time.sleep(20)
    items = new_items()
    if items and '--no-claim' not in a:
        n = len(items)
        items = claim(items)
        if n and not items:
            print('新着なし（全件、別の回が受け持ち中）')
            return
    show(items) if items else print('新着なし')


if __name__ == '__main__':
    main()
