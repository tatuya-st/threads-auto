"""ROOM投稿済みリスト（state/room_posted_itemcodes.md）を投稿ノートの posts で最新化し、候補との照合もする。
11/29 楓依頼：ノートの posts 全件を正として照合リストを最新化／朝リサーチの照合はリスト＋posts の両方で行う。

使い方:
  python3 tools/room_posted_sync.py sync <postsフォルダ>     … リストと state/room_note_posted.tsv を最新化
  python3 tools/room_posted_sync.py check <postsフォルダ> <候補ファイル>
      … 候補（state/room_candidates.md など）の中の「ショップ:数字」と商品URLを、リスト・対応表・posts の全部で照合し、投稿済みを出す
<postsフォルダ> は ArtifactData の posts を out_dir に保存したフォルダ（中に *.json）。
"""
import glob
import json
import os
import re
import sys
import unicodedata
from datetime import datetime, timedelta, timezone

JST = timezone(timedelta(hours=9))
LIST = "state/room_posted_itemcodes.md"
TSV = "state/room_note_posted.tsv"
H_LIST = "## 投稿済み itemcode 一覧"
H_MAP = "## 付録：URLスラッグ → ROOM itemcode 対応表（食い違うものだけ）"


def load_posts(d):
    out = []
    for p in glob.glob(os.path.join(d, "**", "*.json"), recursive=True):
        try:
            with open(p, encoding="utf8") as f:
                j = json.load(f)
        except Exception:
            continue
        j = j.get("data", j) if isinstance(j, dict) else {}
        if j.get("itemcode"):
            out.append(j)
    out.sort(key=lambda x: x.get("postedAt") or 0, reverse=True)
    return out


def slug_of(url):
    m = re.search(r"item\.rakuten\.co\.jp/([^/?#]+)/([^/?#]+)", url or "")
    return f"{m.group(1)}:{m.group(2)}" if m else None


def norm(name):
    s = unicodedata.normalize("NFKC", name or "").lower()
    return re.sub(r"[\s\W_]+", "", s)


def read_list():
    with open(LIST, encoding="utf8") as f:
        lines = f.read().split("\n")
    i_list = lines.index(H_LIST)
    i_map = lines.index(H_MAP)
    codes = [l.strip() for l in lines[i_list + 1:i_map] if re.match(r"^[\w.-]+:\S+$", l.strip())]
    tail = lines[i_map + 1:]
    mp = {}
    for l in tail:
        m = re.match(r"^(\S+) = (\S+)$", l.strip())
        if m:
            mp[m.group(1)] = m.group(2)
    return lines[:i_list], codes, tail, mp


def sync(d):
    posts = load_posts(d)
    head, codes, tail, mp = read_list()
    have = set(codes)
    new = [p["itemcode"] for p in posts if p["itemcode"] not in have]
    seen = set()
    new = [c for c in new if not (c in seen or seen.add(c))]
    add_map = []
    for p in posts:
        s = slug_of(p.get("url"))
        if s and s != p["itemcode"] and s not in mp:
            mp[s] = p["itemcode"]
            add_map.append(f"{s} = {p['itemcode']}")
    allc = new + codes
    now = datetime.now(JST).strftime("%Y-%m-%d %H:%M")
    note = (f"【{now} 栞が最新化（11/29 楓依頼）】投稿ノートの posts（{len(posts)}件）を正として突き合わせ、"
            f"リストに無かった {len(new)}件を先頭に、対応表に {len(add_map)}件を追記。合計 {len(allc)}件。"
            f"照合は tools/room_posted_sync.py check でリスト・対応表・posts の全部を見る。")
    head = [l for l in head if not l.startswith("【") or ("京が最新化" not in l and "栞が最新化" not in l)]
    if head and head[-1] == "":
        head = head[:-1]
    head += [note, ""]
    # 対応表の件数行の前に追記
    t2, done = [], False
    for l in tail:
        if not done and l.startswith("（対応表は"):
            t2 += add_map
            done = True
        t2.append(l)
    if not done:
        t2 += add_map
    with open(LIST, "w", encoding="utf8") as f:
        f.write("\n".join(head + [H_LIST, ""] + allc + [""] + [H_MAP] + t2))
    with open(TSV, "w", encoding="utf8") as f:
        f.write(f"# ROOM投稿ノート（ArtifactData posts）で「投稿済み」になっている商品。{now} 栞が書き出し。候補の照合にはこの表も使う\n")
        f.write("# itemcode\t投稿日\t商品名\tng\n")
        for p in posts:
            dt = datetime.fromtimestamp((p.get("postedAt") or 0) / 1000, JST).strftime("%Y-%m-%d")
            f.write(f"{p['itemcode']}\t{dt}\t{p.get('name','')}\t{'ng' if p.get('ng') else ''}\n")
    print(f"posts {len(posts)}件／リストに追加 {len(new)}件／対応表に追加 {len(add_map)}件／リスト合計 {len(allc)}件")


def check(d, cand):
    posts = load_posts(d)
    _, codes, _, mp = read_list()
    done = set(codes) | {p["itemcode"] for p in posts} | set(mp.keys())
    done |= {s for s in (slug_of(p.get("url")) for p in posts) if s}
    names = {norm(p.get("name")) for p in posts if len(norm(p.get("name"))) >= 6}
    hit = 0
    with open(cand, encoding="utf8") as f:
        for no, line in enumerate(f, 1):
            keys = set(re.findall(r"\b([a-z0-9][\w-]*:\d+)\b", line))
            s = slug_of(line)
            if s:
                keys.add(s)
            why = [k for k in keys if k in done or mp.get(k) in done]
            nm = [n for n in names if n in norm(line)]
            if why or nm:
                hit += 1
                print(f"投稿済み {no}行目：{', '.join(why) or '商品名一致'}｜{line.strip()[:60]}")
    print(f"照合：投稿済み {hit}行（リスト{len(codes)}件・posts{len(posts)}件・対応表{len(mp)}件で照合）")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "sync":
        sync(sys.argv[2])
    elif len(sys.argv) >= 4 and sys.argv[1] == "check":
        check(sys.argv[2], sys.argv[3])
    else:
        print(__doc__)
