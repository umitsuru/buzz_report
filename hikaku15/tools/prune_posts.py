#!/usr/bin/env python3
"""参考投稿をグループ別の新着順と表示回数で整理する。--apply を付けた場合だけ削除する。"""
import argparse
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "posts"
WATCH = {"@kiyo_money28": "kiyo", "@nyp_qoo": "purupuru"}


def candidates(root):
    nums = json.loads((root / "numbers.json").read_text(encoding="utf-8"))["numbers"]
    groups = {"kiyo": [], "purupuru": [], "other": []}
    for folder in root.iterdir():
        if not folder.is_dir() or folder.is_symlink() or folder.name not in nums:
            continue
        try:
            data = json.loads((folder / "raw.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        handle = ((data.get("author") or {}).get("handle") or "").lower()
        group = WATCH.get(handle) or data.get("watch") or "other"
        if group not in groups:
            continue
        metrics = data.get("metrics") or {}
        views = max((v for k, v in metrics.items() if re.search("view|impression", k, re.I)
                     and type(v) in (int, float) and v >= 0), default=None)
        groups[group].append((nums[folder.name], folder, views))

    for group, rows in groups.items():
        keep = 100 if group == "other" else 20
        # 高表示の投稿も直近の件数に含める。表示回数が不明なものは削除しない。
        for no, folder, views in sorted(rows, reverse=True)[keep:]:
            if views is None:
                continue
            if (views <= 5_000_000 if group == "other" else views < 1_000_000):
                yield no, folder, views, group


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="対象の参考投稿を削除する")
    args = parser.parse_args()
    drop = list(candidates(ROOT))
    print(f"削除対象 {len(drop)}件")
    for no, folder, views, group in drop:
        print(" -", no, folder.name, group, views)
        if args.apply:
            shutil.rmtree(folder)
