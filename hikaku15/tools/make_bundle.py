#!/usr/bin/env python3
"""参考投稿（hikaku15/posts/*/raw.json と analysis.md）を1つのファイル posts/bundle.json にまとめる。
参考投稿ページはこれを1回読むだけで一覧を出せる（フォルダごとに何十回も読みに行かなくてよくなる）。"""
import json, pathlib, re, statistics, warnings

warnings.filterwarnings("ignore")


def is_line(d, r):
    """LINEのトーク画面を並べた投稿か。画像の色（水色の背景・緑の吹き出し）と本文の言葉で見分ける（参考投稿ページの「LINE」の絞り込み用）"""
    if re.search(r"LINE|カップルのライン", r.get("text") or ""):
        return True
    try:
        from PIL import Image
    except ImportError:
        return False
    sc = []
    for f in sorted((d / "img").glob("*"))[:8]:
        try:
            px = list(Image.open(f).convert("RGB").resize((60, 80)).getdata())
        except Exception:
            continue
        blue = sum(1 for R, G, B in px if 35 < B - R < 110 and B > 170 and 130 < G < 205 and 95 < R < 175) / len(px)
        green = sum(1 for R, G, B in px if G - R > 40 and G - B > 50 and G > 180) / len(px)
        sc.append((blue, green))
    if not sc:
        return False
    return statistics.median(x[0] for x in sc) > .25 or statistics.median(x[1] for x in sc) > .04 or max(x[1] for x in sc) > .12


root = pathlib.Path(__file__).resolve().parent.parent / "posts"
items = []
for d in sorted(p for p in root.iterdir() if p.is_dir()):
    raw = d / "raw.json"
    if not raw.exists():
        continue
    try:
        r = json.loads(raw.read_text())
    except Exception:
        continue
    a = d / "analysis.md"
    items.append({"folder": d.name, "raw": r, "analysis": a.read_text() if a.exists() else None, "line": is_line(d, r)})
out = root / "bundle.json"
new = json.dumps({"posts": items}, ensure_ascii=False, separators=(",", ":"))
if not out.exists() or out.read_text() != new:
    out.write_text(new)
    print(f"bundle.json: {len(items)} posts")
else:
    print("bundle.json: no change")
