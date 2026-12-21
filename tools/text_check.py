#!/usr/bin/env python3
"""文面照合の道具（12/21 京・マスター許可「進めて」／KAWAI型チェックリストの「原稿照合」担当分）。

投稿の本文に出てくる数字・日付・単位・固有名を、元の資料（候補ファイルなど）と突き合わせ、
書きかけの言葉や言ってはいけない言い方が残っていないかを見る。投稿は止めない。結果を出すだけ。

使い方:
  python3 tools/text_check.py queue/<id>.json [--src state/room/candidates-YYYY-MM-DD.md ...]
  python3 tools/text_check.py 下書き.md --src 元資料.md        … md/txt もそのまま読める
  --src を省くと、その日の state/room/candidates-<日付>.md を自動で探して使う。

結果は KAWAI 型の3つに分ける：
  確認済み … 元の資料に同じ数字・言葉がある
  要修正   … 書きかけ・禁止の言い方・表記ゆれ・形の崩れ（直してから出す）
  未確認   … 元の資料に見つからない数字（人の目で確かめる）
要修正が1件でもあれば終了コード1。
"""
import argparse, glob, json, os, re, sys, unicodedata
from datetime import datetime, timezone, timedelta

JST = timezone(timedelta(hours=9))
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

# 書きかけの言葉（KAWAI：仮の文言・更新漏れ）
PLACEHOLDER = re.compile(r'◯◯|○○|〇〇|●●|XX|ＸＸ|xxx|TODO|TBD|（仮）|\(仮\)|仮タイトル|未定|要確認|ここに|★★★|\?\?\?|？？？')
# 言ってはいけない言い方（CLAUDE.md：確率の言い方・体験や健康効果に見える言葉・在庫や販売の断定）
NG_WORDS = [
    (re.compile(r'伸びる確率|\d+\s*[%％]\s*の確率|確率\s*\d'), '点数を確率の言い方で呼んでいる（「合計◯点」と書く）'),
    (re.compile(r'治る|治ります|効く|効きます|改善します|若返|シミが消え|痩せ|アンチエイジング効果'), '健康・効果を言い切っている'),
    (re.compile(r'使ってみたら|使ってみました|実際に使って|実際に使いました|愛用して|リピしてます'), '体験したように見える言い方'),
    (re.compile(r'在庫あり|当店在庫|お店で販売中|うちのお店で買え'), '在庫・販売を言い切っている（セレクトショップ設定の禁止）'),
    (re.compile(r'最安|日本一|絶対'), '言い切りの強すぎる言葉（根拠が要る）'),
]

YEN = re.compile(r'(\d{1,3}(?:,\d{3})+|\d+)\s*円')
DATE = re.compile(r'(\d{1,2})\s*/\s*(\d{1,2})|(\d{1,2})月(\d{1,2})日')
UNIT = re.compile(r'(\d+(?:\.\d+)?)\s*(mL|ml|ML|ｍｌ|g|kg|cm|mm|包|箱|個|点(?!）| \||$)|枚|本|件)')
STAR = re.compile(r'★\s*(\d\.\d{1,2})')
REVIEW = re.compile(r'レビュー\s*(\d[\d,]*)\s*件?|[（(](\d[\d,]*)件[）)]')


def nfkc(s):
    return unicodedata.normalize('NFKC', s or '')


def num(s):
    return s.replace(',', '')


def load_text(path):
    raw = open(path, encoding='utf-8').read()
    if path.endswith('.json'):
        q = json.loads(raw)
        parts = [('本文', q.get('text', '')), ('返信', q.get('reply', ''))]
        for i, it in enumerate(q.get('items') or [], 1):
            parts.append((f'商品{i}', ' '.join(str(it.get(k, '')) for k in ('name', 'hook', 'price', 'quip'))))
        return parts, q
    return [('文面', raw)], None


def find_src(target, given):
    if given:
        return given
    d = datetime.now(JST).strftime('%Y-%m-%d')
    m = re.search(r'(20\d{2})(\d{2})(\d{2})', os.path.basename(target))
    days = [d] + ([f'{m.group(1)}-{m.group(2)}-{m.group(3)}'] if m else [])
    out = []
    for dd in days:
        out += glob.glob(os.path.join(ROOT, 'state', 'room', f'candidates-{dd}.md'))
    return sorted(set(out))


def check(parts, q, src_text, slot_night):
    ok, fix, unk = [], [], []
    srcn = nfkc(src_text)
    src_yen = {num(x) for x in YEN.findall(srcn)}
    src_units = {(num(a), b.lower().replace('ｍｌ', 'ml')) for a, b in UNIT.findall(srcn)}
    src_stars = set(STAR.findall(srcn))
    src_reviews = {num(a or b) for a, b in REVIEW.findall(srcn)}
    src_dates = set()
    for a, b, c, d in DATE.findall(srcn):
        src_dates.add((int(a or c), int(b or d)))

    all_text = '\n'.join(t for _, t in parts)
    for name, t in parts:
        tn = nfkc(t)
        for m in PLACEHOLDER.finditer(tn):
            fix.append(f'[{name}] 書きかけの言葉「{m.group(0)}」が残っている')
        for rx, why in NG_WORDS:
            for m in rx.finditer(tn):
                fix.append(f'[{name}] 「{m.group(0)}」…{why}')
        if not src_text:
            continue
        # 金額（KAWAI：金額・単位・適用条件）
        for y in YEN.findall(tn):
            (ok if num(y) in src_yen else unk).append(f'[{name}] 金額 {y}円' + ('' if num(y) in src_yen else ' が元の資料に見つからない（合計や割引後なら計算を確かめる）'))
        # 日付
        for a, b, c, d in DATE.findall(tn):
            md = (int(a or c), int(b or d))
            if md[0] > 12 or md[1] > 31:
                continue
            (ok if md in src_dates else unk).append(f'[{name}] 日付 {md[0]}/{md[1]}' + ('' if md in src_dates else ' が元の資料に見つからない'))
        # 容量・個数
        for a, b in UNIT.findall(tn):
            key = (num(a), b.lower().replace('ｍｌ', 'ml'))
            if b in ('件',):
                continue
            (ok if key in src_units else unk).append(f'[{name}] 数量 {a}{b}' + ('' if key in src_units else ' が元の資料に見つからない'))
        for s in STAR.findall(tn):
            (ok if s in src_stars else unk).append(f'[{name}] 評価 ★{s}' + ('' if s in src_stars else ' が元の資料に見つからない'))
        for a, b in REVIEW.findall(tn):
            r = num(a or b)
            (ok if r in src_reviews else unk).append(f'[{name}] レビュー {r}件' + ('' if r in src_reviews else ' が元の資料に見つからない'))

    # 表記の統一（KAWAI：表記の統一）
    an = nfkc(all_text)
    if re.search(r'\d\s*mL', an) and re.search(r'\d\s*ml(?![a-z])', an):
        fix.append('容量の表記が mL と ml で混ざっている')
    if re.search(r'\d\s*円', an) and '税込' in nfkc(src_text) and '税込' not in an and q is None:
        unk.append('価格に「税込」の明記がない（元の資料は税込表記）')
    # 夜の商品投稿の形（CLAUDE.md：【PR】・専用リンク）
    if slot_night and q is not None:
        first = (q.get('text') or '').split('\n', 1)[0]
        if not first.startswith('【PR】'):
            fix.append('1行目の頭が【PR】になっていない')
        urls = re.findall(r'https?://\S+', q.get('text') or '')
        if urls and not all('hb.afl.rakuten.co.jp' in u or 'a8.net' in u for u in urls):
            fix.append('本文に専用リンク（楽天アフィリエイト／A8）以外のURLがある')
        if re.search(r'https?://', q.get('reply') or ''):
            fix.append('返信（2通目）にURLがある（自分の枠以外にURLなし）')
    if not src_text:
        unk.append('元の資料が見つからないため、数字の突き合わせはしていない（--src で渡す）')
    return ok, fix, unk


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('target')
    ap.add_argument('--src', nargs='*', default=[])
    a = ap.parse_args()
    parts, q = load_text(a.target)
    srcs = find_src(a.target, a.src)
    src_text = '\n'.join(open(s, encoding='utf-8').read() for s in srcs if os.path.exists(s))
    night = bool(q and q.get('slot') == 'night')
    ok, fix, unk = check(parts, q, src_text, night)
    print(f'■ 文面照合：{a.target}')
    print('  元の資料：' + ('、'.join(os.path.relpath(s, ROOT) for s in srcs) if srcs else 'なし'))
    for label, rows in (('要修正', fix), ('未確認', unk), ('確認済み', ok)):
        rows = list(dict.fromkeys(rows))
        print(f'【{label}】{len(rows)}件')
        for r in rows:
            print('  - ' + r)
    sys.exit(1 if fix else 0)


if __name__ == '__main__':
    main()
