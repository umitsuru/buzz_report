#!/usr/bin/env python3
"""corrections.jsonl（正本）から corrections.csv（表計算ソフト用）を作り直す。

使い方:  python3 hikaku15/feedback/build_csv.py
- corrections.jsonl に1行足したら、これを1回動かすだけ。
- CSV は Excel / Googleスプレッドシート で文字化けしないよう UTF-8（BOM付き）で書く。
"""
import csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "corrections.jsonl")
DST = os.path.join(HERE, "corrections.csv")
COLS = ["id", "source", "turn", "date", "date_note", "plan_no", "pages", "kind",
        "category", "category2", "instruction", "quote", "quirk", "fix", "result"]

def main():
    rows, ids = [], set()
    with open(SRC, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except json.JSONDecodeError as e:
                sys.exit(f"{n}行目がJSONとして読めません: {e}")
            if r.get("id") in ids:
                sys.exit(f"{n}行目: id {r.get('id')} が重複しています")
            ids.add(r.get("id"))
            r["plan_no"] = " ".join(str(x) for x in r.get("plan_no") or [])
            rows.append(r)
    with open(DST, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in COLS})
    print(f"{len(rows)}件 → {DST}")

if __name__ == "__main__":
    main()
