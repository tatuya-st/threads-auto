#!/usr/bin/env python3
"""施策ログ（12/24 マスター「やれ」・Kredo動画『AI社員でSNS自動化』の「施策を日付つきで全部記録して数字と結びつける」）
- 投稿（state/posted/*.json と queue/<id>.json）から「いつ・どの枠・どんな型（1行目のフック）・どの商品・画像の有無」を拾い、
  手元に保存済みの数字 state/insights_log.json（毎日の保存）から「公開後48時間に一番近い日」の数字を結びつける（毎回APIに取りに行かない）。
- 人が変えたこと（画像の作り方・時刻・言い回しなど）は state/shisaku_notes.jsonl に1行1件で足す：
  {"date":"2026-12-24","who":"京","what":"枠1の1行目を『〜なら、これにします』型に"}
- 出力：state/shisaku-log.md（表）と state/shisaku-log.json
使い方：python3 tools/shisaku_log.py
"""
import json, os, glob, datetime, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = lambda *p: os.path.join(ROOT, *p)
log = json.load(open(S('state', 'insights_log.json'), encoding='utf-8'))
days = sorted(log)
cur = {}
try:
    cur = json.load(open(S('state', 'insights.json'), encoding='utf-8'))
except Exception:
    pass

def metrics_48h(pid, t):
    target = (t + datetime.timedelta(hours=48)).date().isoformat()
    best = None
    for d in days:
        p = log[d].get('posts', {}).get(pid)
        if p is not None and d <= target:
            best = (d, p)
    if best is None and pid in cur.get('posts', {}):
        best = (cur.get('at', '')[:10] + '（最新・48h前）', cur['posts'][pid])
    return best

rows = []
for f in sorted(glob.glob(S('state', 'posted', '*.json'))):
    try:
        p = json.load(open(f, encoding='utf-8'))
    except Exception:
        continue
    pid = p.get('id') or os.path.basename(f)[:-5]
    m = re.match(r'(\d{8})-(\d{4})', pid)
    if not m:
        continue
    t = datetime.datetime.strptime(m.group(1) + m.group(2), '%Y%m%d%H%M')
    q = {}
    qf = S('queue', pid + '.json')
    if os.path.exists(qf):
        try:
            q = json.load(open(qf, encoding='utf-8'))
        except Exception:
            q = {}
    text = (q.get('text') or '').strip()
    hook = text.splitlines()[0][:40] if text else ''
    items = q.get('items') or []
    name = items[0].get('name', '')[:30] if items and isinstance(items[0], dict) else ''
    mt = metrics_48h(pid, t)
    rows.append({
        'id': pid, 'at': t.strftime('%Y-%m-%d %H:%M'), 'slot': q.get('slot') or pid.split('-')[-1],
        'form': q.get('form', ''), 'hook': hook, 'product': name,
        'images': len(q.get('images') or []), 'permalink': p.get('permalink', ''),
        'metrics_day': mt[0] if mt else '', 'metrics': mt[1] if mt else None,
    })

notes = []
nf = S('state', 'shisaku_notes.jsonl')
if os.path.exists(nf):
    for line in open(nf, encoding='utf-8'):
        line = line.strip()
        if line:
            try:
                notes.append(json.loads(line))
            except Exception:
                pass

json.dump({'rows': rows, 'notes': notes}, open(S('state', 'shisaku-log.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
out = ['# 施策ログ（自動生成：python3 tools/shisaku_log.py）', '',
       '数字は state/insights_log.json（毎日保存の手元データ）から、公開後48時間に一番近い日の値。48時間を過ぎた数字は伸び判定に使わない（記録のみ）。', '',
       '## 人が変えたこと（state/shisaku_notes.jsonl）']
out += [f"- {n.get('date','')}｜{n.get('who','')}｜{n.get('what','')}" for n in notes] or ['（まだなし）']
out += ['', '## 投稿と48時間の数字（新しい順）', '', '| 公開 | 枠 | 1行目 | 商品 | 画像 | 閲覧 | いいね | 返信 | 数字の日 |', '|---|---|---|---|---|---|---|---|---|']
for r in reversed(rows):
    mm = r['metrics'] or {}
    out.append(f"| {r['at']} | {r['slot']} | {r['hook'].replace('|','｜')} | {r['product'].replace('|','｜')} | {r['images']} | {mm.get('views','—')} | {mm.get('likes','—')} | {mm.get('replies','—')} | {r['metrics_day']} |")
open(S('state', 'shisaku-log.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(f'施策ログ：投稿{len(rows)}件・人の施策{len(notes)}件 → state/shisaku-log.md')
