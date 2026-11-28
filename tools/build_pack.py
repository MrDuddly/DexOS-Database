#!/usr/bin/env python3
"""png/NNNN.png (32x32, transparent)  ->  pack/sprites/NNNN_s.spr  +  pack/manifest.txt   (what DexOS downloads).

    pip install pillow
    python tools/build_pack.py                  # sprites only
    python tools/build_pack.py --db ../dexos/db # + index.txt and pokemon/*.json from your DexOS db

Run it after adding or replacing PNGs, then commit png/ and pack/. DexOS (Settings > STORAGE > UPDATE DATABASE)
checks every file against pack/manifest.txt (size + CRC32) and downloads only what is missing or different.
Sprites are stored at their native pixels (RGB565, 0x07E0 = transparent), never resampled.
If pack/index.txt and pack/pokemon/*.json exist (copied from a DexOS db folder) they are listed too,
so the same address installs the whole database.
"""
import argparse
import os
import shutil
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pdbfmt as P
try:
    from PIL import Image
except ImportError:
    sys.exit("Needs Pillow:  pip install pillow")

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PNG, PACK = os.path.join(ROOT, "png"), os.path.join(ROOT, "pack")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", help="a DexOS db folder: its index.txt and pokemon/*.json are copied into pack/")
    a = ap.parse_args()
    os.makedirs(os.path.join(PACK, "sprites"), exist_ok=True)
    if a.db:
        src = os.path.join(a.db, "pokemon")
        if not os.path.isdir(src) or not os.path.exists(os.path.join(a.db, "index.txt")):
            sys.exit(f"{a.db}: needs index.txt and pokemon/")
        shutil.copytree(src, os.path.join(PACK, "pokemon"), dirs_exist_ok=True)
        shutil.copy(os.path.join(a.db, "index.txt"), os.path.join(PACK, "index.txt"))
    n = 0
    for f in sorted(os.listdir(PNG)):
        if not f.endswith(".png") or not f[:4].isdigit():
            continue
        img = Image.open(os.path.join(PNG, f)).convert("RGBA")
        if img.width > 96 or img.height > 96:
            sys.exit(f"{f}: bigger than 96x96")
        with open(os.path.join(PACK, "sprites", f[:4] + "_s.spr"), "wb") as o:
            o.write(P.sprite_bytes(img.width, img.height, list(img.getdata())))
        n += 1
    files = []
    pj = os.path.join(PACK, "pokemon")
    if os.path.isdir(pj):
        files += ["pokemon/" + x for x in sorted(os.listdir(pj)) if x.endswith(".json")]
    files += ["sprites/" + x for x in sorted(os.listdir(os.path.join(PACK, "sprites"))) if x.endswith("_s.spr")]
    if os.path.exists(os.path.join(PACK, "index.txt")):
        files.append("index.txt")                  # LAST: an interrupted install never leaves a dangling index
    lines = ["DEXOS-PACK 1"]
    for rel in files:
        data = open(os.path.join(PACK, rel), "rb").read()
        lines.append(f"{len(data)} {zlib.crc32(data) & 0xFFFFFFFF:08x} {rel}")
    with open(os.path.join(PACK, "manifest.txt"), "w", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print(f"{n} sprites converted, manifest.txt with {len(files)} files")


if __name__ == "__main__":
    main()
