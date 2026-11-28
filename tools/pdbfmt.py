"""PocketDex database format helpers (shared by make_sample_db.py and build_db.py).

db/
  index.txt          fixed-width 32-byte records, sorted by number:
                       "0025 1 Pikachu        0399" + padding + "\\n"
                       num(4) gen(1) name(14) type1(2) type2(2); type 99 = none
  pokemon/NNNN.json  details (schema in README)
  sprites/NNNN.spr   56x56 sprite     sprites/NNNN_s.spr  16x16 list icon
                       'P' 'S' w h + w*h little-endian RGB565, 0x07E0 = transparent
"""
import json
import os
import struct
import unicodedata

REC = 32
BIG, SMALL = 56, 16
KEY = 0x07E0
TYPES = ["normal", "fire", "water", "electric", "grass", "ice", "fighting", "poison", "ground",
         "flying", "psychic", "bug", "rock", "ghost", "dragon", "dark", "steel", "fairy"]


def type_id(name):
    return TYPES.index(name.lower()) if name else 99


def ascii_fold(s):
    """The pixel fonts are ASCII only."""
    s = s.replace("♀", " F").replace("♂", " M").replace("é", "e").replace("É", "E")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if ord(c) < 128)
    return " ".join(s.split())


def index_line(num, gen, name, t1, t2):
    s = f"{num:04d} {gen} {ascii_fold(name)[:14]:<14} {type_id(t1):02d}{type_id(t2):02d}"
    return s.ljust(REC - 1) + "\n"


def rgb565(r, g, b):
    v = ((r & 0xF8) << 8) | ((g & 0xFC) << 3) | (b >> 3)
    return KEY + 1 if v == KEY else v


def sprite_bytes(w, h, px):
    """px: iterable of (r, g, b, a), row-major."""
    out = bytearray(b"PS" + bytes([w, h]))
    for r, g, b, a in px:
        out += struct.pack("<H", KEY if a < 128 else rgb565(r, g, b))
    assert len(out) == 4 + w * h * 2
    return bytes(out)


def write_json(path, obj):
    with open(path, "w", encoding="ascii", newline="\n") as f:
        json.dump(obj, f, ensure_ascii=True, separators=(",", ":"))


def write_index(path, rows):
    """rows: list of (num, gen, name, type1, type2). Sorted by number."""
    with open(path, "wb") as f:
        for r in sorted(rows):
            f.write(index_line(*r).encode("ascii"))


def mkdirs(root):
    os.makedirs(os.path.join(root, "pokemon"), exist_ok=True)
    os.makedirs(os.path.join(root, "sprites"), exist_ok=True)


def read_index(path):
    """Returns rows (num, gen, name, type1, type2) from an existing index.txt, or []."""
    rows = []
    try:
        data = open(path, "rb").read().decode("ascii", "replace")
    except OSError:
        return rows
    for i in range(0, len(data) - REC + 1, REC):
        r = data[i:i + REC]
        try:
            t1, t2 = int(r[22:24]), int(r[24:26])
            rows.append((int(r[0:4]), int(r[5]), r[7:21].strip(),
                         TYPES[t1] if t1 < 18 else None, TYPES[t2] if t2 < 18 else None))
        except ValueError:
            pass
    return rows
