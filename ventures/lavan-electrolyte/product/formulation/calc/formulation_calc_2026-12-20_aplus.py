#!/usr/bin/env python3
"""Option A+ arithmetic: Option A "Daily Light" plus 3.0 g creatine monohydrate and vitamin D3.
Reuses the 2026-12-12 script (salt fractions, prices, recipes) unchanged.
Run: python3 -I formulation_calc_2026-12-20_aplus.py > formulation_calc_2026-12-20_aplus_output.txt
Prices: all E/I from marketplace listings (search snippets 2026-12-20, not opened). Not quotes. No selling price used.
"""
import contextlib, importlib.util, io, os

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("base", os.path.join(here, "formulation_calc_2026-12-12.py"))
base = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):      # silence the old script's prints
    spec.loader.exec_module(base)

AM = base.AM
STICK_A_PLUS = 8.0
CREATINE_G = 3.0
M_CRE = 4 * AM["C"] + 9 * AM["H"] + 3 * 14.007 + 2 * AM["O"]
M_MONO = M_CRE + 2 * AM["H"] + AM["O"]
CRE_FRAC = M_CRE / M_MONO

IU_PER_UG = 40.0                 # 1 ug cholecalciferol = 40 IU (standard conversion)
RDA_IU = 600                     # ICMR-NIN 2020, adult men AND women (brief_note.pdf Tables 3 and 4)
LABEL_IU = 480
INPUT_IU = 600
OVERAGE_ALLOWED = 0.30           # Sched. I Table C (adjacent-supplements-screen.md)
PREMIX_IU_PER_G = 100_000        # "100 CWS" type dry premix, assumed potency
premix_g = INPUT_IU / PREMIX_IU_PER_G

PRICE = dict(base.PRICE)
PRICE["creatine monohydrate"] = (300, 450, 1430)
PRICE["vitamin D3 premix 100,000 IU/g"] = (100, 600, 3000)

def cost(g, c):
    return sum(q / 1000 * PRICE[k][c] for k, q in g.items())

def build_aplus(flavour, a2=False):
    g = base.build("A Daily Light", flavour)
    g.pop("erythritol")
    if a2:
        g.pop("Mg-gluconate (anhyd)")
        g["Mg3-citrate2 (anhyd)"] = base.grams_for("Mg3-citrate2 (anhyd)", 30)
    g["creatine monohydrate"] = CREATINE_G
    g["vitamin D3 premix 100,000 IU/g"] = premix_g
    g["erythritol"] = round(STICK_A_PLUS - sum(g.values()), 4)
    assert g["erythritol"] > 0
    return g

def minerals(g):
    na = base.mg_from("NaCl", g.get("NaCl", 0)) + base.mg_from("Na3-citrate.2H2O", g.get("Na3-citrate.2H2O", 0))
    k = base.mg_from("KCl", g.get("KCl", 0))
    mg = base.mg_from("Mg-gluconate (anhyd)", g.get("Mg-gluconate (anhyd)", 0)) + base.mg_from("Mg3-citrate2 (anhyd)", g.get("Mg3-citrate2 (anhyd)", 0))
    return na, k, mg

print("=" * 78)
print("1. CREATINE: monohydrate vs creatine content")
print("=" * 78)
print(f"M creatine {M_CRE:.2f}, M monohydrate {M_MONO:.2f}, creatine fraction {100*CRE_FRAC:.1f} %")
print(f"3.0 g monohydrate = {CREATINE_G*CRE_FRAC:.2f} g creatine -> at or under the 3 g/day Schedule III cap on either reading "
      "(which basis applies = professional question)")
assert CREATINE_G * CRE_FRAC < 3.0 and CREATINE_G <= 3.0

print()
print("=" * 78)
print("2. VITAMIN D3")
print("=" * 78)
ug_in, ug_label = INPUT_IU / IU_PER_UG, LABEL_IU / IU_PER_UG
print(f"RDA (ICMR-NIN 2020, adults, men and women) = {RDA_IU} IU = {RDA_IU/IU_PER_UG:.0f} ug")
print(f"Input {INPUT_IU} IU = {ug_in:.1f} ug = {100*INPUT_IU/RDA_IU:.0f} % RDA")
print(f"Label {LABEL_IU} IU = {ug_label:.1f} ug = {100*LABEL_IU/RDA_IU:.0f} % RDA; input/label = {INPUT_IU/LABEL_IU:.2f} (overage {100*(INPUT_IU/LABEL_IU-1):.0f} %, allowed up to {100*OVERAGE_ALLOWED:.0f} %)")
print(f"Premix at {PREMIX_IU_PER_G:,} IU/g: {INPUT_IU}/{PREMIX_IU_PER_G} = {premix_g*1000:.1f} mg per stick = {premix_g/STICK_A_PLUS*1e6:.0f} ppm of the stick (needs a pre-blend for even mixing)")
assert INPUT_IU <= RDA_IU and INPUT_IU <= LABEL_IU * (1 + OVERAGE_ALLOWED) + 1e-9
assert abs(premix_g * 1000 - 6.0) < 1e-9

print()
print("=" * 78)
print("3. OPTION A+ RECIPES, grams per 8.0 g stick (balance = erythritol)")
print("=" * 78)
WASTE = 0.05
res = {}
for label, fl, a2 in (("A+ Nimbu", "Nimbu", False), ("A+ Orange", "Orange", False), ("A+ Aam panna", "Aam panna", False), ("A2+ Nimbu (Mg citrate; thaumatin not costed)", "Nimbu", True)):
    g = build_aplus(fl, a2)
    na, k, mg = minerals(g)
    tot = sum(g.values())
    print(f"\n--- {label} ---")
    for kk, q in g.items():
        print(f"{kk:58s} {q:8.3f} g")
    print(f"TOTAL {tot:.3f} g | Na {na:.1f} K {k:.1f} Mg {mg:.1f} mg | creatine monohydrate {g['creatine monohydrate']:.2f} g | D3 input {g['vitamin D3 premix 100,000 IU/g']*PREMIX_IU_PER_G:.0f} IU")
    assert abs(na - 250) < 0.5 and abs(k - 100) < 0.5 and abs(mg - 30) < 0.5
    assert g["creatine monohydrate"] == 3.0
    assert g["vitamin D3 premix 100,000 IU/g"] * PREMIX_IU_PER_G <= RDA_IU + 1e-6
    assert abs(tot - STICK_A_PLUS) < 1e-3
    res[label] = (g, [cost(g, c) * (1 + WASTE) for c in range(3)])

print()
print("=" * 78)
print("4. COST per stick, ingredients only, ex-GST, +5 % wastage (E), vs Option A (5 g)")
print("=" * 78)
print(f"{'':44s} {'low':>7s} {'base':>7s} {'high':>7s}")
for label in ("Nimbu", "Orange", "Aam panna"):
    ga = base.build("A Daily Light", label)
    a = [base.cost(ga, c) * (1 + WASTE) for c in range(3)]
    ap = res[f"A+ {label}"][1]
    print(f"Option A  {label:34s} {a[0]:7.2f} {a[1]:7.2f} {a[2]:7.2f}")
    print(f"Option A+ {label:34s} {ap[0]:7.2f} {ap[1]:7.2f} {ap[2]:7.2f}")
    print(f"  delta per stick                              {ap[0]-a[0]:7.2f} {ap[1]-a[1]:7.2f} {ap[2]-a[2]:7.2f}")
    print(f"  delta per 30 sticks                          {30*(ap[0]-a[0]):7.1f} {30*(ap[1]-a[1]):7.1f} {30*(ap[2]-a[2]):7.1f}")
    assert ap[1] > a[1]
cre = [CREATINE_G / 1000 * PRICE["creatine monohydrate"][c] * (1 + WASTE) for c in range(3)]
d3 = [premix_g / 1000 * PRICE["vitamin D3 premix 100,000 IU/g"][c] * (1 + WASTE) for c in range(3)]
print(f"Creatine alone per stick: {cre[0]:.2f} / {cre[1]:.2f} / {cre[2]:.2f}; vitamin D premix: {d3[0]:.3f} / {d3[1]:.3f} / {d3[2]:.3f} (negligible; even a vegan lichen D3 at 10x the price stays under Rs 0.2)")
print("Film and fill are NOT recomputed (8 g fill differs from the 5 g figures in REPORT section F): Unknown until quoted.")

print()
print("=" * 78)
print("5. DISSOLVING AND SWEETNESS CHECKS")
print("=" * 78)
for ml in (250, 300):
    print(f"{ml} ml: creatine {CREATINE_G*1000/ml:.1f} g/L; sodium {base.mmol_l(250, ml):.1f} mmol/L")
print("Creatine monohydrate solubility in water (literature from memory, I, Low): about 6 g/L at 4 C, 14 g/L at 20 C, 34 g/L at 50 C.")
print("=> 3 g in 250 ml (12 g/L) is near saturation at 20 C and over it in cold water; 300 ml (10 g/L) is safer.")
g = res["A+ Nimbu"][0]
sw = g["erythritol"] * 0.65 + g["steviol glycosides (Reb A 97, 50% / Reb M 95, 50% blend)"] * 250
print(f"Sweetness ~ {sw:.2f} g sucrose-equivalent per stick (I); per 300 ml = {100*sw/300:.2f} g/100 ml (same as Option A; erythritol {g['erythritol']:.2f} g)")
print("\nASSERTS PASSED: Na/K/Mg 250/100/30, creatine 3.0 g, vitamin D input <= RDA and within overage, totals = 8.000 g for every recipe.")
