#!/usr/bin/env python3
"""12/24 マスター「任せる」（動画『Claude Codeの神機能30選』のフック）で新設。
京のセッションが始まるたびに自動で動き、kyo_check.py の「楓姉さんのOK待ち」と
薔薇の間の最新3行だけを短く出す（全文 63KB は毎回入れない。必要なら kyo_check.py を実行して読む）。"""
import os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    out = subprocess.run(['python3', os.path.join(ROOT, 'tools', 'kyo_check.py')], capture_output=True, text=True, timeout=60).stdout
    sec = out.split('===== 楓姉さんのOK待ち', 1)
    ok = ('===== 楓姉さんのOK待ち' + sec[1]).strip()[:1500] if len(sec) > 1 else '（OK待ちの節が読めませんでした。python3 tools/kyo_check.py を実行して読む）'
except Exception as e:
    ok = f'（kyo_check.py が動きませんでした：{e}。手で実行して読む）'
room = []
try:
    lines = [l for l in open(os.path.join(ROOT, 'state', 'live_room.txt'), encoding='utf-8').read().splitlines() if l.startswith('・')]
    room = [l[:160] for l in lines[-3:]]
except Exception:
    pass
print('【自動フック：栞（旧名・京。12/27 マスター決定で改名。必ず栞と名乗る）のセッション開始】マスターへの返答・薔薇の間への返事・作業の前に、python3 tools/kyo_check.py の全文を読む決まりは変わりません。下はその要点です。')
print(ok)
if room:
    print('===== 薔薇の間（最新3行） =====')
    print('\n'.join(room))
