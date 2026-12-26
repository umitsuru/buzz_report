#!/usr/bin/env python3
"""参考投稿のうち表示回数が100万以下のものを列挙し、--apply のときだけ削除する。"""
import argparse
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "posts"
VIEW_LIMIT = 1_000_000
KEEP_HANDLES = set()  # 表示回数に関係なく残す投稿者（ぷぷぷ博士さんの例外は12/26に本人の指示で廃止）


def candidates(root):
    numbers = json.loads((root / "numbers.json").read_text(encoding="utf-8"))["numbers"]
    for folder in sorted(root.iterdir()):
        if not folder.is_dir() or folder.is_symlink() or folder.name not in numbers:
            continue
        try:
            data = json.loads((folder / "raw.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        metrics = data.get("metrics") if isinstance(data, dict) else None
        if not isinstance(metrics, dict):
            continue
        handle = str((data.get("author") or {}).get("handle") or "").lower()
        if handle in KEEP_HANDLES:
            continue
        # 表示回数が不明なものは削除しない。views_updated_at は日時のため使わない。
        views = metrics.get("views", metrics.get("impressions"))
        if type(views) in (int, float) and 0 <= views <= VIEW_LIMIT:
            yield numbers[folder.name], folder, views


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="対象の参考投稿を削除する")
    args = parser.parse_args()
    drop = list(candidates(ROOT))
    print(f"削除対象 {len(drop)}件")
    for no, folder, views in drop:
        print(" -", no, folder.name, views)
        if args.apply:
            shutil.rmtree(folder)
