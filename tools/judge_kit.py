"""画像を「実物で」判定するための見せ方セット（判定キット）を作る道具。
11/30 マスター「早急に今すぐ許可する」→ 町・静・雫が文章でなく画像そのものを見て判定できるよう、京が作成。

  python3 tools/judge_kit.py <画像ファイル>

<画像のあるフォルダ>/kit-<画像名>/ に次を作る：
  full.jpg        … 100%（そのまま）の全体
  tile-r<行>c<列>.jpg … 3×3 に分けて2倍に拡大した9枚（全体を漏れなく200%で見る）
  README.md       … 判定の手順と記入欄（京が決めた受け入れ条件7項目）と、各画像の公開URL
楓姉さんは直接接続で、full.jpg と tile 9枚を町・静・雫に画像として渡す（URLで渡せる場合は README のURL）。
"""
import os, sys
from PIL import Image

PAGES = 'https://tatuya-st.github.io/threads-auto/'
RAW = 'https://raw.githubusercontent.com/tatuya-st/threads-auto/main/'

TEMPLATE = """# 実物判定キット：{name}

元画像：`{src}`（{w}×{h}、比率 {ratio}）

## 見る順番（この順を守る。説明文・他の人の判定は、自分の判定を書いてから読む）
1. full.jpg を100%で全体を見る
2. tile 9枚（3×3・各2倍）を左上から右下へ全部見る

## 記入欄（全部埋める。空欄が1つでもあればその判定は無効）
1. 開いた証拠：ファイル名＝ ／ 解像度＝ ／ 比率＝
2. 見た段階：100%全体＝済／未　200%の9枚＝済／未
3. 数え物：人数＝ ／ 腕＝ ／ 手＝ ／ 手ごとの指（親指は別欄）＝手A 親指□＋他□、手B 親指□＋他□ ／ 目＝ ／ 鼻＝ ／ 口＝
4. 質感の瑕疵（肌の点・しみ・後れ毛・崩れ）：通常サイズで見える＝ ／ 拡大でだけ見える＝
5. 顔の目印5点（眉・目・鼻・口・輪郭）の正本との一致数＝ /5
6. 自分の判定（合格／条件つき合格／不合格）と根拠＝
7. 五人で食い違った項目（あれば全員で実物を見直す）＝

## 画像のURL
{urls}
"""


def main():
    src = sys.argv[1]
    im = Image.open(src).convert('RGB')
    w, h = im.size
    name = os.path.splitext(os.path.basename(src))[0]
    out = os.path.join(os.path.dirname(src), f'kit-{name}')
    os.makedirs(out, exist_ok=True)
    files = ['full.jpg']
    im.save(os.path.join(out, 'full.jpg'), quality=93)
    for r in range(3):
        for c in range(3):
            box = (w * c // 3, h * r // 3, w * (c + 1) // 3, h * (r + 1) // 3)
            t = im.crop(box)
            t = t.resize((t.width * 2, t.height * 2), Image.LANCZOS)
            fn = f'tile-r{r + 1}c{c + 1}.jpg'
            t.save(os.path.join(out, fn), quality=93)
            files.append(fn)
    rel = os.path.relpath(out, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) if os.path.isabs(out) else out
    urls = '\n'.join(f'- {f}：{PAGES}{rel}/{f} （予備：{RAW}{rel}/{f}）' for f in files)
    from math import gcd
    g = gcd(w, h)
    open(os.path.join(out, 'README.md'), 'w', encoding='utf-8').write(
        TEMPLATE.format(name=name, src=src, w=w, h=h, ratio=f'{w // g}:{h // g}', urls=urls))
    print(out)


if __name__ == '__main__':
    main()
