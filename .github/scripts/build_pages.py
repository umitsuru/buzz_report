"""Cloudflare Pages 用の公開ファイルだけを新しい _site に集める。原本は変更しない。"""
import base64
import hashlib
import json
import os
from pathlib import Path
from shutil import copyfile

ROOT = Path(__file__).resolve().parents[2]
PLANS = Path("hikaku15/plans")
POSTS = Path("hikaku15/posts")
SKIP = {".git", ".github", ".agents", "_site", "raw", "view"}  # view は GitHub から直接読む
# カタログは廃止。既存の投稿案から参照される画風画像と styles.json は残す。
CATALOG = {Path("hikaku15/studio") / n for n in ("index.html", "original_styles.json", "README.md")}


def public_plans(plans):
    rejected = [p for p in plans if p.get("botsu") and not p.get("posted")]
    rejected.sort(key=lambda p: (p.get("botsu_at") or p.get("created") or "", p["no"]),
                  reverse=True)
    hidden = {p["folder"] for p in rejected[20:]}
    visible = [p for p in plans if p["folder"] not in hidden]
    return visible, hidden


def dump(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def build(root):
    out = root / "_site"
    out.mkdir()  # 必ず新規作成。古いファイルがあるディレクトリは使い回さない
    index = PLANS / "index.json"
    # まとめ画像（sheet.jpg）と小さい画像（thumb.jpg）の作り忘れ・古いものを、公開のときに補う
    try:
        import sys
        sys.path.insert(0, str(root / "hikaku15/tools"))
        import make_sheets
        make_sheets.run(root / PLANS)
    except Exception as e:
        print(f"まとめ画像は作れませんでした（公開は続けます）：{e}")
    plans, hidden = public_plans(json.loads((root / index).read_text(encoding="utf-8")))
    dump(out / index, plans)
    print(f"ボツ公開 {sum(bool(p.get('botsu')) for p in plans)}件、公開対象外 {len(hidden)}件")

    # No.107 などから他の案の ref/ を参照している場合、共有の見本だけは維持する。
    covers = {(PLANS / p["cover"]) for p in plans if p.get("cover")}
    hidden_dirs = {PLANS / name for name in hidden}
    for parent, dirs, names in os.walk(root):
        rel = Path(parent).relative_to(root)
        dirs[:] = [d for d in dirs if d not in SKIP and not d.startswith("old_v")]
        if rel in hidden_dirs:
            dirs[:] = [d for d in dirs if d == "ref"]
            continue
        if rel.parent == POSTS and "thumb" in dirs:
            # 1枚目だけで一覧を表示できるようにし、残りは投稿ごとにまとめる。
            dirs.remove("thumb")
            images = [p for p in sorted((root / rel / "thumb").glob("*.jpg"))
                      if p.is_file() and not p.is_symlink()]
            if images:
                cover, *others = images
                dest = out / rel / "thumb"
                dest.mkdir(parents=True, exist_ok=True)
                copyfile(cover, dest / cover.name)
                if others:
                    dump(out / rel / "thumbs.json", {
                        p.name: base64.b64encode(p.read_bytes()).decode("ascii") for p in others
                    })
        for name in names:
            path = rel / name
            if path == index or path in CATALOG:
                continue
            # Cloudflare の上限（1回に2万ファイル）を超えないよう、指示文は公開しない。ページは GitHub の原本を読む
            if rel.parts[:2] == PLANS.parts and (name.endswith((".md", ".py", ".txt")) or name == ".gitkeep"):
                continue
            if hidden_dirs.intersection(rel.parents) and path not in covers:
                continue
            src = root / path
            if src.is_symlink() or src.stat().st_size > 24 * 1024 * 1024:
                continue
            dest = out / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            copyfile(src, dest)
    # 投稿案ページに版の印を入れる（開きっぱなしの古いページが、自分で読み直せるように）
    page = out / PLANS / "index.html"
    html = page.read_text(encoding="utf-8")
    page.write_text(html.replace("__VER__", hashlib.sha256(html.encode()).hexdigest()[:12], 1), encoding="utf-8")
    total = sum(p.is_file() for p in out.rglob('*'))
    print(f"公開ファイル数: {total}（上限 20000）")
    if total > 19000:
        print(f"::warning::公開ファイル数が {total} です。上限 20000 に近いので、減らしてください")


if __name__ == "__main__":
    build(ROOT)
