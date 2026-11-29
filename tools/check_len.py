#!/usr/bin/env python3
"""11/29 楓警告（Issue #60）：投稿の本文が Threads の上限500文字以内かを、作った時点で機械確認する。
11/29 楓警告（Issue #61）：items キーの有無も同時に確かめる（無いと画像なしの文字だけ投稿）。
使い方: python3 tools/check_len.py queue/<id>.json [...]  （引数なしなら、まだ出していない queue 全部）
【PR】の自動付与やリンク差し替えで少し増えるので、480文字を超えたら注意として知らせる。"""
import glob, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = sys.argv[1:] or [f for f in sorted(glob.glob(os.path.join(ROOT, 'queue', '*.json')))
                         if not os.path.exists(os.path.join(ROOT, 'state', 'posted', os.path.basename(f)))]
bad = 0
for f in files:
    q = json.load(open(f, encoding='utf-8'))
    for k in ('text', 'reply'):
        n = len(q.get(k) or '')
        if n > 500:
            bad += 1
            print(f'不合格 {os.path.basename(f)} {k}：{n}文字（上限500）')
        elif n > 480:
            print(f'注意 {os.path.basename(f)} {k}：{n}文字（500まで残り{500 - n}）')
    # 11/29 楓警告（Issue #61）：items も full_image も無いキューは画像なし（文字だけ）の投稿になる。作った時点で知らせる
    qid = os.path.splitext(os.path.basename(f))[0]
    has_img = os.path.exists(os.path.join(ROOT, 'images', qid + '.png'))
    if not q.get('full_image') and not q.get('items') and (q.get('kind') != 'talk' or q.get('image')) and not has_img:
        # 11/29 楓警告（Issue #64）：画像つきの形（kind が talk 以外）なのに画像の元が無いと、Threads の画像URI取得が400で落ちる
        bad += 1
        print(f'不合格 {os.path.basename(f)}：kind={q.get("kind")} は画像つきで出るのに items・full_image・images/{qid}.png のどれも無い（Issue #64 の形）')
    elif not q.get('full_image') and not q.get('items') and not has_img:
        print(f'注意 {os.path.basename(f)}：items も full_image も無い（画像なしの文字だけ投稿になる。意図どおりか確認）')
    elif q.get('items') is not None and not isinstance(q.get('items'), list):
        bad += 1
        print(f'不合格 {os.path.basename(f)}：items が一覧（list）になっていない')
print('機械確認：全部合格（500文字以内・形式OK）' if not bad else f'機械確認：不合格{bad}件')
sys.exit(1 if bad else 0)
