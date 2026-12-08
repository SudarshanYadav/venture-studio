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

# ---------------------------------------------------------------- Pack A "Quiet Ledger", layout-matched (2026-12-08)
# Used by art/pack-a/scripts/*. 30-stick monthly carton per product/packaging-formats.md section 00 (BETTER spec).
# Change the name, colours or label text here only; re-run pack_a_art.py, then pack_a_scene.py.
PACK_A = dict(
    W=81.0, H=114.0, D=66.0,      # carton outer mm (packaging-formats.md s.00)
    BOARD=0.5,                    # board calliper mm (textured uncoated ~350 gsm, provisional)
    TUCK=15.0,                    # tuck flap depth mm
    GLUE=12.0,                    # glue flap mm
    FIELD=0.54,                   # flavour colour field: top fraction of the front (layout-matched zone split)
    COUNT=30, STICK_G=5,          # sticks per carton, g per stick
    INSERT=(76.0, 108.0),         # insert card mm
)
FLAVOUR_FOOD_NAME = {  # name of food per label-draft.md s.1 (wording to be confirmed by a food-law professional)
    "nimbu": "Instant drink mix, lime-lemon flavour",
    "orange": "Instant drink mix, orange flavour",
    "aam panna": "Instant drink mix, aam panna style",
}
INGREDIENTS = {  # label-draft.md s.1 (nimbu verbatim; orange and aam panna built from its variant lines)
    "nimbu": "Erythritol, Acidity regulator (INS 330), Sodium chloride, Potassium chloride, Magnesium citrate, "
             "Lemon fruit powder, Flavouring substances (lime-lemon), Sweetener (steviol glycosides INS 960), "
             "Anticaking agent (INS 551)",
    "orange": "Erythritol, Acidity regulator (INS 330), Sodium chloride, Potassium chloride, Magnesium citrate, "
              "Orange fruit powder, Carrot powder (colour), Flavouring substances (orange), "
              "Sweetener (steviol glycosides INS 960), Anticaking agent (INS 551)",
    "aam panna": "Erythritol, Raw mango powder, Black salt, Sodium chloride, Potassium chloride, Magnesium citrate, "
                 "Cumin powder, Flavouring substances (raw mango), Sweetener (steviol glycosides INS 960), "
                 "Anticaking agent (INS 551)",
}
NUTRITION = [  # label-draft.md s.3, ESTIMATES for nimbu; reused as dummy values for the other flavours
    ("Energy (kcal)", "60", "3"), ("Protein (g)", "0", "0"), ("Carbohydrate (g)", "76", "3.8"),
    ("  of which total sugars (g)", "4", "0.2"), ("  of which added sugars (g)", "0", "0"),
    ("Total fat (g)", "0", "0"), ("Sodium (mg)", "5,000", "250"), ("Potassium (mg)", "2,000", "100"),
    ("Magnesium (mg)", "600", "30"),
]
LABEL = dict(  # dummy identifiers, all from label-draft.md s.1 and s.4
    allergen="Contains: no allergens declared by us.",
    use="Empty one stick into 250 ml of water. Stir until dissolved. Serve cool.",
    storage="Store in a cool, dry place. Once a stick is opened, use immediately.",
    net="Net quantity: 150 g (30 sticks x 5 g)",
    mrp="MRP Rs 2,100.00 (inclusive of all taxes)",
    batch="Batch No.: B2612-001", mfg="Mfg: 12/2026", bb="Best before: 12/2027",
    lic_owner="Lic. No. 1XXXXXXXXXXXXX", lic_mfr="Lic. No. 1YYYYYYYYYYYYY",
    marketed="Marketed by: {BRAND} Pvt Ltd, 12 Sample Road, Bengaluru 560001",
    manufactured="Manufactured by: ABC Foods, Plot 0, Industrial Area",
    care="Customer care: hello@example.invalid / +91 00000 00000, Mon-Sat 10:00-18:00",
    origin="Product of India",
    ean="890000000000",   # 12 digits; check digit computed (dummy, no GS1 prefix purchased)
    stick_mrp="Pack of 30: Rs 2,100 (incl. of all taxes)",
    stick_use="Mix 1 stick in 250 ml water", stick_store="Store in a cool, dry place",
)
