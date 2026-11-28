# DexOS Database

Banco de dados completo do [DexOS](https://github.com/MrDuddly/DexOS): dados dos 1025 Pokémon + ícones de caixa **32×32**.
É daqui que o DexOS instala e atualiza tudo, direto pelo Wi-Fi.

```
png/       0001.png … 1025.png   sprites editáveis (32x32, pixel-perfect, nunca redimensionar)
pack/      o que o DexOS baixa:  manifest.txt, sprites/NNNN_s.spr, pokemon/NNNN.json, index.txt
tools/     build_pack.py         gera pack/ a partir de png/ (+ dados) e recalcula o manifest
```

## No DexOS
O DexOS já vem apontando para `https://raw.githubusercontent.com/MrDuddly/DexOS-Database/main/pack/`.
Conecte o Wi-Fi (Settings > WI-FI) e use **Settings > STORAGE > UPDATE DATABASE** (confere tudo, baixa só o que falta ou mudou)
ou **REPLACE ALL FILES** (baixa tudo de novo). Outro endereço: arquivo `db/pack.url` com uma linha.

## Publicar os dados (uma vez, quem mantém)
Com uma pasta `db/` do DexOS já completa (index.txt + pokemon/):

    pip install pillow
    python tools/build_pack.py --db ../caminho/para/db
    git add png pack && git commit -m "update" && git push

## Trocar ou adicionar um sprite
Coloque o PNG 32×32 em `png/NNNN.png` (número da Dex Nacional), rode `python tools/build_pack.py`, faça commit de `png/` e `pack/`.

## Créditos
Veja [CREDITS.md](CREDITS.md). Projeto de fã, sem fins lucrativos, não afiliado à Nintendo, Game Freak ou The Pokémon Company.
