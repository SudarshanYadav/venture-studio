"""Swappable brand inputs for the Lavan pack renders (round 6, light paper, level ring + wordmark).
Change WORDMARK / DESCRIPTOR / FLAVOURS here, re-run make_textures.py, then re-render.
The name "maximus" is an uncleared placeholder (RED on name check)."""
WORDMARK = "maximus"
DESCRIPTOR = "electrolyte mix"
INK = "#14201B"; PAPER = "#F6F1E7"; STONE = "#5A5E55"; VEG = "#0A7B2E"
# name, colour, ring fill level (fraction of ring filled with paper, round 6 values), name lines
FLAVOURS = [
    ("nimbu",     "#F2D22E", 1/3, ["nimbu"]),
    ("orange",    "#EE6A1F", 2/3, ["orange"]),
    ("aam panna", "#7BAE3F", 1.0, ["aam", "panna"]),
]
# Provisional physical sizes in mm (see art/renders/pack-assumptions.md)
CARTON_W, CARTON_H, CARTON_D = 81.0, 114.0, 46.0
STICK_W, STICK_L, STICK_T = 32.0, 108.0, 3.6
STICK_SEAL = 9.0   # crimped end seal length, each end
