# DexOS Database

Complete database for [DexOS](https://github.com/MrDuddly/DexOS): data for all 1025 Pokémon plus **32×32** box icons.
DexOS installs and updates everything from here, straight over Wi-Fi.

```
png/       0001.png ... 1025.png   editable sprites (32x32, pixel-perfect, never resize)
pack/      what DexOS downloads:   manifest.txt, sprites/NNNN_s.spr, pokemon/NNNN.json, index.txt
tools/     build_pack.py           builds pack/ from png/ (+ data) and recomputes the manifest
```

## In DexOS
DexOS points at `https://raw.githubusercontent.com/MrDuddly/DexOS-Database/main/pack/` by default.
Connect Wi-Fi (Settings > WI-FI) and use **Settings > STORAGE > UPDATE DATABASE** (checks everything, downloads only what is
missing or changed) or **REPLACE ALL FILES** (downloads everything again). Another address: a one-line `db/pack.url` file.

## Publishing the data (once, by the maintainer)
With a complete DexOS `db/` folder (index.txt + pokemon/):

    pip install pillow
    python tools/build_pack.py --db ../path/to/db
    git add -A && git commit -m "update" && git push

## Replacing or adding a sprite
Put the 32×32 PNG in `png/NNNN.png` (National Dex number), run `python tools/build_pack.py`, commit `png/` and `pack/`.

## Credits
See [CREDITS.md](CREDITS.md). Fan project, non-commercial, not affiliated with Nintendo, Game Freak or The Pokémon Company.

## Themes
Themes (`themes/index.txt` and `themes/<name>/theme.cfg` + `.tim` images, built with DexOS `tools/themes.py build`) travel in the
same pack: `build_pack.py --db <db>` copies them, and UPDATE DATABASE installs them (Settings > DISPLAY > THEME).

## Game icons
`icons_png/` holds the 32×32 game icons (source) and `pack/icons/` their `.spr` versions used by the WHERE tab.
Missing games (Omega Ruby, Alpha Sapphire, Let's Go, Brilliant Diamond, Shining Pearl, Legends Arceus, Scarlet, Violet) are drawn
by DexOS as a white 32×32 base until you add `icons_png/<slug>.png` and run `python tools/build_pack.py` (it converts the PNGs too).
