#!/usr/bin/env python3
"""ROOM候補の重複・投稿済みチェック（機械ゲート）。

候補ファイル（state/room_candidates.md）に出てくる itemcode（ショップ:数字）と
商品URLを、投稿済みの正本 state/room_note_posted.tsv と旧リスト
state/room_posted_itemcodes.md に突き合わせる。
- HIT（itemcode一致）: 投稿済み確定。終了コード1で落とす。
- WARN（商品名の近似一致）: 人の目で確認が要る分。終了コードは変えない。
使い方: python3 tools/check_room_dupes.py [候補ファイル]
"""
import re
import sys
import unicodedata

CAND_PATH = sys.argv[1] if len(sys.argv) > 1 else "state/room_candidates.md"
TSV_PATH = "state/room_note_posted.tsv"
OLD_PATH = "state/room_posted_itemcodes.md"

CODE_RE = re.compile(r"([a-z0-9][a-z0-9\-_]*:[0-9]{5,})")


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s).lower()
    return re.sub(r"[\s　・/／|｜【】\[\]（）()「」『』\-—ー~〜]+", "", s)


posted_codes = set()
posted_names = []
with open(TSV_PATH, encoding="utf-8") as f:
    for line in f:
        if line.startswith("#") or "\t" not in line:
            continue
        parts = line.rstrip("\n").split("\t")
        if parts and ":" in parts[0]:
            posted_codes.add(parts[0].strip())
        if len(parts) >= 3 and parts[2].strip():
            posted_names.append((parts[0].strip(), parts[2].strip()))

old_codes = set()
try:
    with open(OLD_PATH, encoding="utf-8") as f:
        old_codes = set(CODE_RE.findall(f.read()))
except FileNotFoundError:
    pass

with open(CAND_PATH, encoding="utf-8") as f:
    cand_text = f.read()

cand_codes = sorted(set(CODE_RE.findall(cand_text)))
hits, warns = [], []
for code in cand_codes:
    if code in posted_codes:
        hits.append((code, "TSV（投稿ノート posts）"))
    elif code in old_codes:
        hits.append((code, "旧リスト"))

posted_norm = [(c, n, norm(n)) for c, n in posted_names if len(norm(n)) >= 8]
for lineno, line in enumerate(cand_text.splitlines(), 1):
    if "item.rakuten.co.jp" not in line:
        continue
    nl = norm(line)
    for c, n, nn in posted_norm:
        if nn and nn in nl:
            warns.append((lineno, c, n))
            break

print(f"候補itemcode: {len(cand_codes)}件 / 投稿済み正本: {len(posted_codes)}件 / 旧リスト: {len(old_codes)}件")
for code, src in hits:
    print(f"HIT  {code} は投稿済み（{src}）")
for lineno, c, n in warns[:20]:
    print(f"WARN {CAND_PATH}:{lineno} 商品名が投稿済み「{n}（{c}）」と近似")
if hits:
    print(f"結果: HIT {len(hits)}件 → 候補から外すこと")
    sys.exit(1)
print("結果: HIT 0件（itemcode一致なし）")
