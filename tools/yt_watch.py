#!/usr/bin/env python3
"""京課長のYouTube監視道具（2026-12-18、マスター指示「京にYouTubeを監視させろ」）。

使い方:
  python3 tools/yt_watch.py search "Muse AI 使い方" [件数]
      検索して 動画ID | タイトル | 再生数 | チャンネル | 長さ(秒) を出す
  python3 tools/yt_watch.py info <動画URLまたはID>
      タイトル・再生数・投稿日・説明文・字幕の有無を出す
  python3 tools/yt_watch.py subs <動画URLまたはID>
      日本語自動字幕を会話文（タグ・重複除去済み）で出す。字幕が無ければその旨を出す

動画そのものの再生はできない。字幕のある動画は中身を追える。
字幕が無い動画は info の説明文＋タイトル＋サムネイルURLで判定し、
「字幕なし・中身未確認」と記録すること（見たことにしない）。
公開情報のみ。対象チャンネルへの接触（登録・いいね・コメント）はしない。
"""
import os
import re
import subprocess
import sys
import tempfile

YTDLP_PKG = os.path.expanduser("~/workspace/tools/yt-dlp-pkg")


def run_ytdlp(args, timeout=180):
    env = dict(os.environ)
    env["PYTHONPATH"] = YTDLP_PKG + os.pathsep + env.get("PYTHONPATH", "")
    return subprocess.run(
        [sys.executable, "-m", "yt_dlp", "--skip-download", "--no-warnings"] + args,
        capture_output=True, text=True, timeout=timeout, env=env,
    )


def video_url(v):
    if v.startswith("http"):
        return v
    return f"https://www.youtube.com/watch?v={v}"


def cmd_search(query, count=5):
    r = run_ytdlp([
        "--print", "%(id)s | %(title)s | 再生%(view_count)s | %(channel)s | %(duration)s秒 | %(upload_date)s",
        f"ytsearch{count}:{query}",
    ])
    print(r.stdout.strip() or "(結果なし)")
    if r.returncode != 0:
        print(r.stderr.strip()[-500:], file=sys.stderr)


def cmd_info(v):
    r = run_ytdlp([
        "--print", "タイトル: %(title)s\nチャンネル: %(channel)s\n再生数: %(view_count)s\n投稿日: %(upload_date)s\n長さ: %(duration)s秒\nサムネイル: %(thumbnail)s\n字幕(手動): %(subtitles)j\n自動字幕の言語数: %(automatic_captions)j\n説明文:\n%(description)s",
        video_url(v),
    ])
    out = r.stdout
    # 字幕辞書は長いので言語キーだけに絞る
    out = re.sub(r'"https?://[^"]+"', '""', out)
    print(out[:6000])
    if r.returncode != 0:
        print(r.stderr.strip()[-500:], file=sys.stderr)


def clean_vtt(text):
    lines = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith(("WEBVTT", "Kind:", "Language:")):
            continue
        if "-->" in line or re.fullmatch(r"\d+", line):
            continue
        line = re.sub(r"<[^>]+>", "", line).strip()
        if line and (not lines or lines[-1] != line):
            lines.append(line)
    return "\n".join(lines)


def cmd_subs(v):
    import time
    for attempt in range(3):
        with tempfile.TemporaryDirectory() as td:
            r = run_ytdlp([
                "--write-auto-subs", "--write-subs", "--sub-langs", "ja",
                "--sub-format", "vtt", "-o", os.path.join(td, "subs-%(id)s"),
                video_url(v),
            ])
            files = [f for f in os.listdir(td) if f.endswith(".vtt")]
            if files:
                with open(os.path.join(td, files[0]), encoding="utf-8") as fh:
                    print(clean_vtt(fh.read()))
                return
            if "not a bot" in r.stderr:
                # YouTubeのロボット判定は間欠的。少し待って再試行する（連打しない）
                if attempt < 2:
                    time.sleep(30)
                    continue
                print("取得失敗：YouTubeのロボット判定（字幕の有無は未確認）。時間を置いて再試行し、それでも駄目なら「中身未確認」と記録すること。")
                return
            print("字幕なし（日本語字幕・自動字幕とも取得できず）。info の説明文で判定し「中身未確認」と記録すること。")
            return


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    cmd, arg = sys.argv[1], sys.argv[2]
    if cmd == "search":
        cmd_search(arg, int(sys.argv[3]) if len(sys.argv) > 3 else 5)
    elif cmd == "info":
        cmd_info(arg)
    elif cmd == "subs":
        cmd_subs(arg)
    else:
        print(__doc__)
        sys.exit(1)
