#!/usr/bin/env python3
"""Formulation arithmetic for the product ("Lavan", placeholder).

Everything the REPORT states in mg, g, mmol/L or Rs per stick is computed here.
Run:  python3 -I formulation_calc_2026-12-12.py > formulation_calc_2026-12-12_output.txt

Tags: all prices are E (estimate) from marketplace listings / search snippets,
never quotes. Selling price is NOT used or set anywhere in this file.
"""

# ---------- 1. atomic masses (g/mol, IUPAC standard values, rounded) ----------
AM = dict(H=1.008, C=12.011, O=15.999, Na=22.990, K=39.098, Mg=24.305,
          Ca=40.078, Zn=65.38, Cl=35.45)


def mw(f):
    return sum(AM[e] * n for e, n in f.items())


# ---------- 2. salt forms: formula (dict), element, atoms of the element ------
# fraction = (n_element * atomic mass) / molar mass
FORMS = {
    # name: (formula, element, n_element)
    "NaCl": (dict(Na=1, Cl=1), "Na", 1),
    "KCl": (dict(K=1, Cl=1), "K", 1),
    # trisodium citrate dihydrate Na3C6H5O7.2H2O
    "Na3-citrate.2H2O": (dict(Na=3, C=6, H=5 + 4, O=7 + 2), "Na", 3),
    # tripotassium citrate monohydrate K3C6H5O7.H2O
    "K3-citrate.H2O": (dict(K=3, C=6, H=5 + 2, O=7 + 1), "K", 3),
    # magnesium gluconate anhydrous Mg(C6H11O7)2
    "Mg-gluconate (anhyd)": (dict(Mg=1, C=12, H=22, O=14), "Mg", 1),
    # magnesium gluconate dihydrate
    "Mg-gluconate.2H2O": (dict(Mg=1, C=12, H=22 + 4, O=14 + 2), "Mg", 1),
    # trimagnesium dicitrate anhydrous Mg3(C6H5O7)2
    "Mg3-citrate2 (anhyd)": (dict(Mg=3, C=12, H=10, O=14), "Mg", 3),
    # magnesium malate anhydrous MgC4H4O5
    "Mg-malate (anhyd)": (dict(Mg=1, C=4, H=4, O=5), "Mg", 1),
    # magnesium chloride hexahydrate
    "MgCl2.6H2O": (dict(Mg=1, Cl=2, H=12, O=6), "Mg", 1),
    # magnesium oxide
    "MgO": (dict(Mg=1, O=1), "Mg", 1),
    # calcium citrate tetrahydrate Ca3(C6H5O7)2.4H2O
    "Ca3-citrate2.4H2O": (dict(Ca=3, C=12, H=10 + 8, O=14 + 4), "Ca", 3),
    # zinc citrate dihydrate Zn3(C6H5O7)2.2H2O
    "Zn3-citrate2.2H2O": (dict(Zn=3, C=12, H=10 + 4, O=14 + 2), "Zn", 3),
}
FRAC = {k: AM[el] * n / mw(f) for k, (f, el, n) in FORMS.items()}
CL_IN_NACL = AM["Cl"] / mw(FORMS["NaCl"][0])
CL_IN_KCL = AM["Cl"] / mw(FORMS["KCl"][0])

# Steviol-equivalent fraction of common steviol glycosides (steviol 318.45 g/mol)
STEVIOL = 318.45
GLYC_MW = {"Reb A": 967.01, "Reb M": 1291.35, "Stevioside": 804.87}
STEV_FRAC = {k: STEVIOL / v for k, v in GLYC_MW.items()}

print("=" * 78)
print("1. MASS FRACTION OF THE ELEMENT IN EACH SALT FORM (computed from molar mass)")
print("=" * 78)
for k, v in FRAC.items():
    f = FORMS[k][0]
    print(f"{k:24s} M = {mw(f):8.2f} g/mol   {FORMS[k][1]:>2s} = {100*v:6.2f} %   "
          f"(1 g gives {1000*v:6.1f} mg {FORMS[k][1]})")
print(f"Cl in NaCl = {100*CL_IN_NACL:.2f} %, Cl in KCl = {100*CL_IN_KCL:.2f} %")
print("Steviol-equivalent fraction (steviol 318.45 / glycoside M):",
      {k: round(100 * v, 1) for k, v in STEV_FRAC.items()}, "%")


def grams_for(form, mg_el):
    """grams of the salt form needed to supply mg_el of its element."""
    return mg_el / 1000.0 / FRAC[form]


def mg_from(form, grams):
    return grams * 1000.0 * FRAC[form]


# ---------- 3. price table, Rs per kg ex-tax: (low, base, high). ALL E -----------
# Sources: sources.md rows P1-P12 (listing prices, snippets) and the 2026-11-29
# research REPORT (IndiaMART ranges). None is a quote.
PRICE = {
    "NaCl": (5, 20, 45),
    "KCl": (30, 50, 250),
    "Na3-citrate.2H2O": (75, 90, 205),
    "K3-citrate.H2O": (130, 190, 210),
    "Mg-gluconate (anhyd)": (100, 280, 900),
    "Mg3-citrate2 (anhyd)": (225, 350, 900),
    "citric acid": (60, 80, 120),
    "malic acid": (100, 150, 250),          # I: no listing opened
    "erythritol": (200, 275, 450),          # listings 200-450; one outlier 950 ignored
    "steviol glycosides (Reb A 97, 50% / Reb M 95, 50% blend)":
        (0.5 * 2000 + 0.5 * 8000, 0.5 * 7000 + 0.5 * 25781, 0.5 * 8220 + 0.5 * 25781),
    "natural flavour powder (lime/lemon/orange/mango)": (400, 1500, 4000),  # I, L
    "lemon fruit powder": (130, 285, 300),
    "amchur / raw-mango powder": (90, 220, 300),
    "orange colour (carrot/beta-carotene, fruit-veg)": (300, 800, 2000),   # I
    "silicon dioxide (INS 551) anticaking": (150, 250, 400),               # I
    "black salt (kala namak)": (40, 90, 150),
    "cumin powder": (200, 350, 500),                                       # I
    "coconut water powder": (600, 900, 1400),                              # I, L
    "resistant maltodextrin (Fibersol-type)": (400, 700, 1100),            # I
}

# ---------- 4. formulations (grams per 5.0 g stick) ----------------------------
STICK_G = 5.0

TARGETS = {
    "A Daily Light": dict(Na=250, K=100, Mg=30),
    "B Strong (sweat-day)": dict(Na=500, K=200, Mg=60),
    "C Coconut-base Daily": dict(Na=250, K=100, Mg=30),
}


def build(name, flavour):
    t = TARGETS[name]
    g = {}
    # sodium: 80 % of the sodium from NaCl, 20 % from trisodium citrate (rounder taste)
    g["NaCl"] = grams_for("NaCl", 0.8 * t["Na"])
    g["Na3-citrate.2H2O"] = grams_for("Na3-citrate.2H2O", 0.2 * t["Na"])
    g["KCl"] = grams_for("KCl", t["K"])
    g["Mg-gluconate (anhyd)"] = grams_for("Mg-gluconate (anhyd)", t["Mg"])
    g["citric acid"] = 0.50 if name != "B Strong (sweat-day)" else 0.45
    g["malic acid"] = 0.10 if flavour in ("Orange", "Aam panna") else 0.0
    g["steviol glycosides (Reb A 97, 50% / Reb M 95, 50% blend)"] = 0.008
    g["silicon dioxide (INS 551) anticaking"] = 0.05
    if flavour == "Nimbu":
        g["natural flavour powder (lime/lemon/orange/mango)"] = 0.10
        g["lemon fruit powder"] = 0.20
        g["black salt (kala namak)"] = 0.03
    elif flavour == "Orange":
        g["natural flavour powder (lime/lemon/orange/mango)"] = 0.12
        g["orange colour (carrot/beta-carotene, fruit-veg)"] = 0.02
    elif flavour == "Aam panna":
        g["natural flavour powder (lime/lemon/orange/mango)"] = 0.08
        g["amchur / raw-mango powder"] = 0.35
        g["cumin powder"] = 0.03
        g["black salt (kala namak)"] = 0.03
    if name.startswith("C"):
        g["coconut water powder"] = 1.00
    used = sum(g.values())
    g["erythritol"] = round(STICK_G - used, 4)        # bulking balance
    assert g["erythritol"] > 0, (name, flavour, used)
    return g


def element_mg(g):
    mg = dict(Na=0.0, K=0.0, Mg=0.0, Cl=0.0)
    mg["Na"] = mg_from("NaCl", g.get("NaCl", 0)) + mg_from("Na3-citrate.2H2O", g.get("Na3-citrate.2H2O", 0))
    mg["K"] = mg_from("KCl", g.get("KCl", 0))
    mg["Mg"] = mg_from("Mg-gluconate (anhyd)", g.get("Mg-gluconate (anhyd)", 0))
    mg["Cl"] = g.get("NaCl", 0) * 1000 * CL_IN_NACL + g.get("KCl", 0) * 1000 * CL_IN_KCL
    return mg


def cost(g, col):
    return sum(q / 1000.0 * PRICE[k][col] for k, q in g.items())   # q g * Rs/kg /1000


def cost_lines(g):
    rows = []
    for k, q in g.items():
        rows.append((k, q, [q / 1000.0 * PRICE[k][c] for c in range(3)]))
    return rows


print()
print("=" * 78)
print("2. FORMULATIONS, grams per 5.0 g stick (balance = erythritol)")
print("=" * 78)
summary = {}
for name in TARGETS:
    flavs = ["Nimbu", "Orange", "Aam panna"]
    for fl in flavs:
        if name.startswith("B") and fl != "Nimbu":
            continue
        if name.startswith("C") and fl != "Orange":
            continue
        g = build(name, fl)
        mg = element_mg(g)
        print(f"\n--- {name} / {fl} ---")
        print(f"{'ingredient':58s} {'g/stick':>8s} {'Rs low':>8s} {'Rs base':>8s} {'Rs high':>8s}")
        for k, q, cs in cost_lines(g):
            print(f"{k:58s} {q:8.3f} {cs[0]:8.3f} {cs[1]:8.3f} {cs[2]:8.3f}")
        tot = [cost(g, c) for c in range(3)]
        print(f"{'TOTAL (ingredients only, ex-tax, no wastage)':58s} {sum(g.values()):8.3f} {tot[0]:8.3f} {tot[1]:8.3f} {tot[2]:8.3f}")
        print(f"minerals per stick (recomputed from salt grams x fraction): "
              f"Na {mg['Na']:.1f} mg, K {mg['K']:.1f} mg, Mg {mg['Mg']:.1f} mg, Cl {mg['Cl']:.1f} mg")
        summary[(name, fl)] = (g, mg, tot)

# ---------- 5. sodium concentration (mmol/L) -----------------------------------
print()
print("=" * 78)
print("3. SODIUM CONCENTRATION IN THE GLASS (mmol/L) = (mg Na / 22.99) / litres")
print("=" * 78)


def mmol_l(mg_na, ml):
    return mg_na / AM["Na"] / (ml / 1000.0)


rows = [
    ("Supply6 Salts, 800 mg in 500 ml (own directions)", 800, 500),
    ("UP&RUN, 1000 mg in 500 ml (own site, low end of 500-1000 ml)", 1000, 500),
    ("UP&RUN, 1000 mg in 1000 ml", 1000, 1000),
    ("HydraSalt, 304 mg in 250 ml (pack says 250 ml)", 304, 250),
    ("Fast&Up Reload tablet, 180 mg in 250 ml", 180, 250),
    ("Dr Morepen Hydrolyte, 200 mg in 250 ml", 200, 250),
    ("Option A, 250 mg in 250 ml", 250, 250),
    ("Option A, 250 mg in 300 ml", 250, 300),
    ("Option B, 500 mg in 500 ml", 500, 500),
    ("Option B, 500 mg in 400 ml", 500, 400),
    ("Reference: WHO reduced-osmolarity formula sodium (published figure, NOT our product)", None, None),
]
for label, mgna, ml in rows:
    if mgna is None:
        print(f"{label:85s} 75 mmol/L (figure from foodresearchlab page, opened)")
    else:
        print(f"{label:85s} {mmol_l(mgna, ml):6.1f} mmol/L")
print("Sodium chloride equivalent of Option A in 250 ml: "
      f"{250/1000/ (AM['Na']/mw(FORMS['NaCl'][0])) / 0.25 * 100 / 1000:.3f} % w/v "
      "(= g NaCl per 100 ml)")

# ---------- 6. reconstruct competitor sticks from label mg -> does it add up? ----
print()
print("=" * 78)
print("4. DO THE COMPETITOR LABELS ADD UP? Salt grams implied by the printed mg")
print("=" * 78)
# Supply6: 4 g stick. Na 800 (NaCl), K 200 (KCl), Mg 60 (gluconate), Zn 5.5 (zinc citrate), Fibersol 0.4 g
sup = dict(NaCl=grams_for("NaCl", 800), KCl=grams_for("KCl", 200),
           MgGluc_anh=grams_for("Mg-gluconate (anhyd)", 60),
           MgGluc_2H2O=grams_for("Mg-gluconate.2H2O", 60),
           ZnCit=grams_for("Zn3-citrate2.2H2O", 5.5), Fibersol=0.4)
print("Supply6 (4.0 g stick) implied grams:", {k: round(v, 3) for k, v in sup.items()})
s_anh = sup["NaCl"] + sup["KCl"] + sup["MgGluc_anh"] + sup["ZnCit"] + sup["Fibersol"]
s_hyd = sup["NaCl"] + sup["KCl"] + sup["MgGluc_2H2O"] + sup["ZnCit"] + sup["Fibersol"]
print(f"  listed ingredients (anhydrous gluconate) = {s_anh:.3f} g; (dihydrate) = {s_hyd:.3f} g; "
      f"stick = 4.0 g -> room left for citric acid, flavour, stevia = {4-s_anh:.3f} / {4-s_hyd:.3f} g")
print(f"  Supply6 chloride from NaCl+KCl = {sup['NaCl']*1000*CL_IN_NACL + sup['KCl']*1000*CL_IN_KCL:.0f} mg (not printed)")
# Supply6 sodium in grams of NaCl: ~51% of the stick mass
print(f"  NaCl share of the 4 g stick = {100*sup['NaCl']/4:.1f} %")

# UP&RUN 6 g: Na 1000 (NaCl), K 200 (KCl), Mg 60 (Mg malate)
up = dict(NaCl=grams_for("NaCl", 1000), KCl=grams_for("KCl", 200), MgMalate=grams_for("Mg-malate (anhyd)", 60))
print("UP&RUN (6.0 g stick) implied grams:", {k: round(v, 3) for k, v in up.items()},
      f"-> sum {sum(up.values()):.3f} g; left for citric acid, flavour, INS 551, stevia, mangosteen extract = {6-sum(up.values()):.3f} g")

# HydraSalt 6 g: Na 304 (NaCl), K 200 (citrate), Mg 250 (citrate), Ca 100 (citrate), coconut powder 1.107 g,
# vit C 65 + B3 11 + B6 1.9 mg, L-citrulline malate 100 mg, boron 1 mg
hs = dict(NaCl=grams_for("NaCl", 304), Kcit=grams_for("K3-citrate.H2O", 200),
          Mgcit=grams_for("Mg3-citrate2 (anhyd)", 250), Cacit=grams_for("Ca3-citrate2.4H2O", 100),
          coconut=1.107, vitC=0.065, B3=0.011, B6=0.0019, citrulline=0.100)
print("HydraSalt (6 g stick) implied grams:", {k: round(v, 3) for k, v in hs.items()})
hs_sum = sum(hs.values())
print(f"  sum of listed = {hs_sum:.3f} g of 6.0 g; left for acid, sweetener, flavour, lycopene = {6-hs_sum:.3f} g")
print(f"  chloride if all from NaCl = {304/AM['Na']*AM['Cl']:.1f} mg vs label 462.6 mg (diff {462.6-304/AM['Na']*AM['Cl']:.1f} mg)")

# ---------- 7. steviol glycoside ceiling in the glass --------------------------
print()
print("=" * 78)
print("5. STEVIOL-GLYCOSIDE CEILING (FSSAI Appendix A, 14.1.4: 200 mg/kg 'as steviol equivalents')")
print("=" * 78)
for ml in (250, 300, 500):
    kg = ml / 1000.0  # 1 ml ~ 1 g (E)
    max_steviol = 200 * kg
    print(f"glass {ml} ml (~{kg:.2f} kg): max {max_steviol:.0f} mg steviol equivalents = "
          f"{max_steviol/STEV_FRAC['Reb A']:.0f} mg Reb A or {max_steviol/STEV_FRAC['Reb M']:.0f} mg Reb M")
print("Design dose 8 mg glycosides per stick = "
      f"{8*STEV_FRAC['Reb M']:.1f}-{8*STEV_FRAC['Reb A']:.1f} mg steviol equivalents (Reb M..Reb A) "
      "-> far below the ceiling; the limit is not what constrains the formula.")
for lab, fr in (("Reb M", STEV_FRAC["Reb M"]), ("Reb A", STEV_FRAC["Reb A"])):
    se = 8 * fr
    print(f"If the 200 mg/kg limit were read on the POWDER AS SOLD: 8 mg {lab} in a 5 g stick = {se:.2f} mg steviol eq / 0.005 kg = "
          f"{se/0.005:.0f} mg/kg (above 200). Read on the diluted drink (250 ml): {se/0.25:.1f} mg/kg (below 200). "
          "Which reading applies = professional question.")
SUC_EQ = dict(erythritol=0.65, steviol_glyc=250.0)   # sweetness vs sucrose, I (typical literature values)
g = summary[("A Daily Light", "Nimbu")][0]
sw = g["erythritol"] * SUC_EQ["erythritol"] + g["steviol glycosides (Reb A 97, 50% / Reb M 95, 50% blend)"] * SUC_EQ["steviol_glyc"]
print(f"Option A Nimbu sweetness ~ {sw:.2f} g sucrose-equivalent per stick "
      f"(= {100*sw/250:.2f} g/100 ml in 250 ml; a sugar soft drink is ~10 g/100 ml). I, not tasted.")

# ---------- 8. the 'sugar free' threshold applied to the stick -------------------
print()
print("=" * 78)
print("6. 'SUGAR FREE' THRESHOLD (<= 0.5 g sugars per 100 g, FSSAI claims compendium) APPLIED TO A 5 g STICK")
print("=" * 78)
print(f"0.5 g/100 g on a 5.0 g stick = {0.5*5.0/100*1000:.0f} mg sugars per stick (if judged on the powder as sold)")
print(f"Supply6 prints 0.1 g total sugar in a 4 g stick = {0.1/4*100:.1f} g/100 g -> above 0.5 g/100 g (so a 'sugar free' claim would not follow from its own table).")
print(f"Option C coconut powder 1.0 g at an assumed 60-80 % sugars = {600:.0f}-{800:.0f} mg sugars per stick = {60/5*100/100:.0f}-{80/5*100/100:.0f} g/100 g (E; assay needed)")

# ---------- 9. cost block for the finance rerun --------------------------------
print()
print("=" * 78)
print("7. COST BLOCK (ingredients only, ex-GST, Rs; E from listings; 30-stick carton)")
print("=" * 78)
WASTE = 0.05   # 5 % blending / filling loss allowance (I)
print(f"wastage allowance on powder = {100*WASTE:.0f} % (I)")
print(f"{'option / flavour':36s} {'low/stick':>9s} {'base/stick':>10s} {'high/stick':>10s} "
      f"{'low/30':>8s} {'base/30':>8s} {'high/30':>8s}")
for key, (g, mg, tot) in summary.items():
    t = [x * (1 + WASTE) for x in tot]
    print(f"{key[0][:20]+' / '+key[1]:36s} {t[0]:9.2f} {t[1]:10.2f} {t[2]:10.2f} "
          f"{30*t[0]:8.1f} {30*t[1]:8.1f} {30*t[2]:8.1f}")

print()
print("Cross-check against the 2026-11-29 desk estimate (4 g sachet, 500 mg Na, 200 K, 50 Mg, IndiaMART bulk): Rs 0.87 per sachet.")
# recompute that older figure with the new price table for a like-for-like
old = dict(NaCl=grams_for("NaCl", 500), KCl=grams_for("KCl", 200), Mgc=grams_for("Mg3-citrate2 (anhyd)", 50))
old_cost = (old["NaCl"] * PRICE["NaCl"][1] + old["KCl"] * PRICE["KCl"][1]
            + old["Mgc"] * PRICE["Mg3-citrate2 (anhyd)"][1]) / 1000
print(f"salts only for that spec at today's base prices = Rs {old_cost:.2f} per stick "
      "(salts are cheap; sweetener, flavour and Mg form drive the cost).")

# ---------- 10. what moves cost most in Option A Nimbu (base case) ---------------
print()
print("=" * 78)
print("8. COST DRIVERS, Option A Nimbu, base case (Rs per stick, share of total)")
print("=" * 78)
g = summary[("A Daily Light", "Nimbu")][0]
tot_b = cost(g, 1)
for k, q, cs in sorted(cost_lines(g), key=lambda r: -r[2][1]):
    print(f"{k:58s} Rs {cs[1]:6.3f}  {100*cs[1]/tot_b:5.1f} %")

# ---------- 10b. Mg source swap: gluconate vs citrate in Option A (30 mg Mg) -------
print()
print("=" * 78)
print("8b. MAGNESIUM FORM SWAP, 30 mg Mg per stick (base / low / high price, Rs per stick)")
print("=" * 78)
for form, pk in (("Mg-gluconate (anhyd)", "Mg-gluconate (anhyd)"), ("Mg3-citrate2 (anhyd)", "Mg3-citrate2 (anhyd)")):
    q = grams_for(form, 30)
    print(f"{form:24s} {q:6.3f} g   Rs low {q/1000*PRICE[pk][0]:.3f}  base {q/1000*PRICE[pk][1]:.3f}  high {q/1000*PRICE[pk][2]:.3f}")
print("Gluconate is 5.9 % Mg (bulky: 0.51 g of a 5 g stick); citrate is 16.2 % Mg (0.19 g) but is sour and less soluble (I).")

# ---------- 11. sanity asserts ------------------------------------------------
for key, (g, mg, tot) in summary.items():
    t = TARGETS[key[0]]
    assert abs(mg["Na"] - t["Na"]) < 0.5 and abs(mg["K"] - t["K"]) < 0.5 and abs(mg["Mg"] - t["Mg"]) < 0.5
    assert abs(sum(g.values()) - STICK_G) < 1e-3
print("\nASSERTS PASSED: every option returns its target Na/K/Mg from the salt grams, and sums to 5.000 g.")
