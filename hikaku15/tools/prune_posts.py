#!/usr/bin/env python3
"""参考投稿の整理。残すもの：表示800万超えの投稿すべて＋きよ・ぷるぷるの投稿すべて＋それ以外の最新100件（番号の大きい順）。
使い方：python3 hikaku15/tools/prune_posts.py        （消す対象を表示するだけ）
        python3 hikaku15/tools/prune_posts.py --apply （実際に消す）"""
import json, re, shutil, sys
from pathlib import Path
root = Path(__file__).resolve().parent.parent / "posts"
KEEP, BIG = 100, 8_000_000
WATCH = {"@kiyo_money28", "@nyp_qoo"}  # 必ず全部残すアカウント（2026/12/20〜）
nums = json.loads((root / "numbers.json").read_text())["numbers"]
def views(d):
    try:
        r = json.loads((d / "raw.json").read_text())
    except Exception:
        return None
    if r.get("watch") or ((r.get("author") or {}).get("handle") or "").lower() in WATCH:
        return None  # きよ・ぷるぷるは消さない
    m = r.get("metrics") or {}
    v = [x for k, x in m.items() if re.search("view|impression", k, re.I) and isinstance(x, (int, float))]
    return max(v) if v else 0
dirs = [d for d in root.iterdir() if d.is_dir()]
rest = []
for d in dirs:
    v = views(d)
    if v is None or v > BIG or d.name not in nums:  # 読めない・番号がまだない投稿は消さない
        continue
    rest.append((nums[d.name], d))
rest.sort()
drop = [d for _, d in rest[:-KEEP]] if len(rest) > KEEP else []
print(f"全{len(dirs)}件 / 800万超え以外 {len(rest)}件 / 消す {len(drop)}件")
for d in drop:
    print(" -", nums[d.name], d.name)
    if "--apply" in sys.argv:
        shutil.rmtree(d)
