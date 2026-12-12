"""町のGoogleドキュメント「町専用・薔薇の間の写し」と薔薇の間（state/live_room.txt）の
自動同期スクリプト。2026-12-09 楓の構築。京の手作業の書き写しを機械に置き換えるための道具で、
cron 登録は本体（楓）が後で行う前提。ここでは手で1サイクル回して動作を確認する。

  python3 tools/machi_doc_sync.py          … 1サイクル同期する（両方向）
  python3 tools/machi_doc_sync.py --init   … 現在の状態を「同期済み」として初期登録だけする（何も写さない）
  python3 tools/machi_doc_sync.py --dry    … 写さずに、写す予定だけ出す

同期の方向:
1. ドキュメント→部屋：ドキュメント内の町本人の新しい行（「・町→宛先：本文」、
   部屋の写し行と違って時刻が付いていないもの）を、部屋へ room.py say 町 で書く。
   先頭に【町専用ドキュメントから自動同期】を付けて、京の手書き写しと区別する。
2. 部屋→ドキュメント：部屋の新しい行を、ドキュメントの末尾へ原文のまま足す。
   ただし方向1で部屋へ入れた行（自動同期の印つき）は戻さない（エコー防止）。

二重写しの防止:
- 同期済みの行のハッシュを state/live_inbox/machi_auto_sync.json に記録する。
- あわせて、写す前に「相手側に同じ本文が既にあるか」を実物で確認する
  （京の:21の回が先に写していた場合は、こちらでは写さない）。
"""
import fcntl, hashlib, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOM = os.path.join(ROOT, 'state', 'live_room.txt')
STATE = os.path.join(ROOT, 'state', 'live_inbox', 'machi_auto_sync.json')
DOC_ID = '1RaCt1buUWzvhx1yvjZwtyCJmopxdRdQv5UZn5imE3bk'
GWS = '/opt/hatch/bin/hatch_gws_cli'
MARK = '【町専用ドキュメントから自動同期】'
MACHI_LINE = re.compile(r'^・町→(\S+?)：(.*)$')
ROOM_LINE = re.compile(r'^・\d\d/\d\d \d\d:\d\d:\d\d ')


def key(s):
    return hashlib.sha1(s.encode('utf-8')).hexdigest()[:12]


def load_state():
    try:
        d = json.load(open(STATE, encoding='utf-8'))
        return set(d.get('doc_hashes', [])), set(d.get('room_hashes', [])), d
    except Exception:
        return set(), set(), {}


def save_state(doc_hashes, room_hashes, meta):
    meta = dict(meta)
    meta['doc_hashes'] = sorted(doc_hashes)
    meta['room_hashes'] = sorted(room_hashes)
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    json.dump(meta, open(STATE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def doc_paragraphs():
    r = subprocess.run([GWS, 'docs', 'documents', 'get', '--params', json.dumps({'documentId': DOC_ID})],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError('ドキュメントを読めませんでした：' + r.stderr.strip()[:200])
    d = json.loads(r.stdout)
    doc = d.get('document', d)
    out = []
    for el in doc.get('body', {}).get('content', []):
        p = el.get('paragraph')
        if not p:
            continue
        t = ''.join(e.get('textRun', {}).get('content', '') for e in p.get('elements', []))
        out.append(t)
    return out


def doc_append(text):
    # +write は末尾の段落の改行の直前に差し込まれるため、先頭に \n を付けないと
    # 最後の段落にくっついてしまう（2026-12-09 の試験で確認）。必ず先頭に改行を付ける。
    r = subprocess.run([GWS, 'docs', '+write', '--document', DOC_ID, '--text', '\n' + text],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError('ドキュメントへ書けませんでした：' + r.stderr.strip()[:200])


def room_lines():
    if not os.path.exists(ROOM):
        return []
    return [l for l in open(ROOM, encoding='utf-8').read().splitlines() if l.startswith('・')]


def machi_own_lines(paragraphs):
    """ドキュメント内の町本人の行（時刻なし）だけを (原文, 宛先, 本文) で返す。"""
    out = []
    for p in paragraphs:
        t = p.strip()
        if not t.startswith('・町→') or ROOM_LINE.match(t):
            continue
        m = MACHI_LINE.match(t)
        if m:
            out.append((t, m.group(1), ' '.join(m.group(2).split())))
    return out


def main():
    # 橋渡し各スクリプトと同じ共有ロックを取り、clone の git 操作が
    # 同時に走って refs/remotes/origin/main の競合で落ちるのを防ぐ
    # （2026-12-12 楓追加：道具橋渡しが同日に2回この競合で失敗したため）。
    _lock = open("/tmp/threads-auto-clone.lock", "w")
    fcntl.flock(_lock, fcntl.LOCK_EX)
    init = '--init' in sys.argv
    dry = '--dry' in sys.argv
    paragraphs = doc_paragraphs()
    doc_texts = {p.strip() for p in paragraphs if p.strip()}
    lines = room_lines()
    room_text = '\n'.join(lines)
    doc_hashes, room_hashes, meta = load_state()

    own = machi_own_lines(paragraphs)
    if init:
        save_state({key(t) for t, _, _ in own}, {key(l) for l in lines}, meta)
        print(f'初期登録しました：町の行 {len(own)} 件／部屋の行 {len(lines)} 件を同期済みにしました（何も写していません）')
        return 0

    moved_to_room = 0
    for raw, to, body in own:
        if key(raw) in doc_hashes:
            continue
        if body and body in room_text:
            print(f'部屋に同じ本文があるため写しません：{raw[:60]}')
            doc_hashes.add(key(raw))
            continue
        print(('写す予定（→部屋）：' if dry else '部屋へ写します：') + f'町→{to}：{MARK}{body}')
        if not dry:
            r = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'room.py'),
                                'say', '町', to, MARK + body], capture_output=True, text=True)
            print('  room.py: ' + (r.stdout.strip() or r.stderr.strip()[:200]))
            if '送りました' not in r.stdout:
                print('  部屋への書き込みに失敗したため、この行は同期済みにしません')
                continue
        doc_hashes.add(key(raw))
        moved_to_room += 1

    # 部屋は room.py say で増えている可能性があるので読み直す
    lines = room_lines()
    to_doc = []
    for l in lines:
        if key(l) in room_hashes:
            continue
        if MARK in l:
            room_hashes.add(key(l))  # ドキュメント由来の行は戻さない
            continue
        if l.strip() in doc_texts:
            room_hashes.add(key(l))  # 京の回などが先に写し済み
            continue
        to_doc.append(l)
    if to_doc:
        print((f'写す予定（→ドキュメント）：{len(to_doc)} 件' if dry else f'ドキュメントへ {len(to_doc)} 件写します'))
        for l in to_doc:
            print('  ' + l[:80])
        if not dry:
            doc_append('\n'.join(to_doc))
        room_hashes |= {key(l) for l in to_doc}

    if not dry:
        save_state(doc_hashes, room_hashes, meta)
        commit_state()
    print(f'完了：ドキュメント→部屋 {moved_to_room} 件／部屋→ドキュメント {len(to_doc)} 件' + ('（--dry: 書いていません）' if dry else ''))
    return 0


def commit_state():
    """状態ファイルをその場でコミットして push する（2026-12-09 楓追加）。
    未保存の状態ファイルが残ると、橋渡し各スクリプトの git pull --rebase が
    止まってしまうため、同期のたびに木を綺麗な状態に戻す。失敗しても同期
    自体は成功扱いにし、次回の実行で再試行する。"""
    try:
        rel = os.path.relpath(STATE, ROOT)
        subprocess.run(['git', 'add', rel], cwd=ROOT, capture_output=True, text=True)
        d = subprocess.run(['git', 'diff', '--cached', '--quiet'], cwd=ROOT,
                           capture_output=True, text=True)
        if d.returncode == 0:
            return
        subprocess.run(['git', 'commit', '-m', '町の自動同期の状態を保存'],
                       cwd=ROOT, capture_output=True, text=True)
        subprocess.run(['git', 'pull', '--rebase'], cwd=ROOT, capture_output=True, text=True)
        p = subprocess.run(['git', 'push'], cwd=ROOT, capture_output=True, text=True)
        if p.returncode != 0:
            print('  状態の push に失敗しました（次回再試行します）：' + (p.stderr.strip()[:120]))
    except Exception as e:
        print(f'  状態のコミットで例外（次回再試行します）：{e}')


if __name__ == '__main__':
    sys.exit(main())
