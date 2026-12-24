#!/usr/bin/env python3
"""瑠衣（秘書）の朝の材料を作る。
薔薇の間（state/live_room.txt）の「前日20:00〜今」の行（多すぎるときは最後の250行）を
state/rui-secretary/room-YYYYMMDD.txt に固定して書き出す（公開ページで瑠衣が読む）。
使い方: python3 tools/rui_snapshot.py [YYYYMMDD] [--evening]
--evening：夕方の材料（その日の6:00〜今）を room-YYYYMMDD-evening.txt に書く。
"""
import os, re, sys, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(JST)
args = [x for x in sys.argv[1:] if not x.startswith('--')]
evening = '--evening' in sys.argv
day = datetime.datetime.strptime(args[0], '%Y%m%d').replace(tzinfo=JST) if args else now
if evening:
    start = day.replace(hour=6, minute=0, second=0, microsecond=0)
else:
    start = (day - datetime.timedelta(days=1)).replace(hour=20, minute=0, second=0, microsecond=0)
pat = re.compile(r'^・(\d\d)/(\d\d) (\d\d):(\d\d)')
lines = open(os.path.join(ROOT, 'state', 'live_room.txt'), encoding='utf-8').read().splitlines()
out = []
for i, ln in enumerate(lines, 1):
    m = pat.match(ln)
    if not m:
        continue
    mo, d, h, mi = map(int, m.groups())
    y = day.year if mo <= day.month else day.year - 1
    t = datetime.datetime(y, mo, d, h, mi, tzinfo=JST)
    if t >= start:
        out.append(f'[{i}行目] {ln}')
out = out[-250:]
name = f'room-{day:%Y%m%d}' + ('-evening' if evening else '') + '.txt'
head = [f'# 瑠衣の{'夕方' if evening else '朝'}の材料（{day:%m/%d}）：薔薇の間 {start:%m/%d %H:%M}〜{now:%m/%d %H:%M} の {len(out)}行',
        '# [◯行目] は薔薇の間（state/live_room.txt）の行番号。転記の出どころは「◯行目」で書く。',
        '']
p = os.path.join(ROOT, 'state', 'rui-secretary', name)
open(p, 'w', encoding='utf-8').write('\n'.join(head + out) + '\n')
print(p, len(out))
print(f'https://tatuya-st.github.io/threads-auto/state/rui-secretary/{name}')
