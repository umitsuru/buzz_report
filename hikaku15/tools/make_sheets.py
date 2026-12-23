"""投稿案ごとに「全部つなげた1枚」（NNN/sheet.jpg）と、一覧用の小さい画像（NNN/thumb.jpg）を作る。

使い方：
  python3 hikaku15/tools/make_sheets.py          … 変わった投稿案だけ全部作り直す
  python3 hikaku15/tools/make_sheets.py 343 350  … 番号を指定
画像が3枚しかなければ、3枚だけをつなげる。投稿済み・ボツの案は sheet.jpg を作らない（thumb.jpg は作る）。
画像が前と同じなら何もしないので、何度実行してもよい。要 Pillow。
"""
import hashlib
import json
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

VERSION = b"v1"


def digest(files):
    h = hashlib.sha1(VERSION)
    for n, f in files:
        h.update(str(n).encode())
        h.update(f.read_bytes())
    return h.hexdigest().encode()


def same(path, key):
    try:
        with Image.open(path) as im:
            return im.info.get("comment") == key
    except Exception:
        return False


def font(size):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default()


def load(f, w, h=None):
    im = Image.open(f)
    if im.format == "JPEG":
        im.draft("RGB", (w * 2, (h or w * 3) * 2))
    im = im.convert("RGB")
    r = w / im.width if h is None else min(w / im.width, h / im.height)
    return im.resize((max(1, round(im.width * r)), max(1, round(im.height * r))), Image.LANCZOS)


def make_sheet(files, out, key):
    n = len(files)
    cols = n if n <= 3 else 3 if n <= 6 else 4 if n <= 8 else 5
    cell = {1: 900, 2: 700, 3: 560, 4: 460}.get(cols, 380)
    with Image.open(files[0][1]) as im:
        ratio = im.height / im.width
    ch = round(cell * min(max(ratio, 0.5), 2.4))
    rows, gap = math.ceil(n / cols), 6
    sheet = Image.new("RGB", (cols * cell + (cols - 1) * gap, rows * ch + (rows - 1) * gap), (24, 24, 26))
    d = ImageDraw.Draw(sheet)
    fo = font(22)
    for k, (page, f) in enumerate(files):
        im = load(f, cell, ch)
        x, y = (k % cols) * (cell + gap), (k // cols) * (ch + gap)
        sheet.paste(im, (x + (cell - im.width) // 2, y + (ch - im.height) // 2))
        t = str(page)
        w = int(d.textlength(t, font=fo)) + 16
        d.rounded_rectangle((x + cell - w - 5, y + ch - 35, x + cell - 5, y + ch - 5), 8, fill=(0, 0, 0))
        d.text((x + cell - 5 - w / 2, y + ch - 20), t, font=fo, fill=(255, 255, 255), anchor="mm")
    sheet.save(out, quality=80, optimize=True, progressive=True, comment=key)


def run(plans_dir, only=None):
    plans_dir, made = Path(plans_dir), []
    for p in json.loads((plans_dir / "index.json").read_text(encoding="utf-8")):
        if only and p["no"] not in only:
            continue
        d, ext = plans_dir / p["folder"], p.get("img_ext") or "jpg"
        files = [] if p.get("images_stale") else [
            (i, f) for i in range(1, int(p.get("pages") or 0) + 1)
            if (f := d / "images" / f"{i:02d}.{ext}").is_file()]
        sheet, thumb = d / "sheet.jpg", d / "thumb.jpg"
        if not files:
            continue
        try:
            key = digest(files[:1])
            if not same(thumb, key):
                load(files[0][1], 200).save(thumb, quality=80, comment=key)
                made.append(str(thumb))
            if p.get("posted") or p.get("botsu"):
                continue
            key = digest(files)
            if not same(sheet, key):
                make_sheet(files, sheet, key)
                made.append(str(sheet))
        except Exception as e:  # 1つ失敗しても、ほかの案は続ける
            print(f"No.{p['no']} は作れませんでした：{e}")
    print(f"まとめ画像・小さい画像を作成：{len(made)}件")
    return made


if __name__ == "__main__":
    run(Path(__file__).resolve().parents[1] / "plans", {int(a) for a in sys.argv[1:]} or None)
