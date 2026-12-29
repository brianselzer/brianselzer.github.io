#!/usr/bin/env python3
"""Publish ONE approved image to a Lab project, only after Brian approves it in writing.
Usage: python3 _lab/apply_art.py <slug> hero|logo|gallery <path-to-image> "<alt text>" ["<caption>"]
Resizes to 1600px wide WebP into img/lab/, updates _lab/data.json, then rebuilds. Needs Pillow."""
import json, os, sys, subprocess
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
slug, kind, path, alt = sys.argv[1:5]; cap = sys.argv[5] if len(sys.argv) > 5 else ""
D = json.load(open(os.path.join(ROOT, "_lab/data.json"), encoding="utf-8"))
p = next(x for x in D["projects"] if x["slug"] == slug)
im = Image.open(path).convert("RGB"); w = min(1600, im.width); im = im.resize((w, round(im.height * w / im.width)))
n = 1 + len(p.get("gallery", [])) if kind == "gallery" else 0
name = f"{slug}-{'hero' if kind in ('hero','logo') else 'g%d' % n}.webp"
os.makedirs(os.path.join(ROOT, "img/lab"), exist_ok=True); im.save(os.path.join(ROOT, "img/lab", name), "WEBP", quality=80)
entry = {"src": f"/img/lab/{name}", "w": im.width, "h": im.height, "alt": alt}
if kind in ("hero", "logo"):
    if kind == "logo": entry["fit"] = "contain"
    p["image"] = entry
else: entry["caption"] = cap; p.setdefault("gallery", []).append(entry)
json.dump(D, open(os.path.join(ROOT, "_lab/data.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
subprocess.run([sys.executable, os.path.join(ROOT, "_lab/build.py")], check=True)
