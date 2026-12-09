"""Formulation calc for the Humantra-class brief (2026-12-09). Run: python3 formulation_calc.py
All reference values are typed in with their source; ingredient prices are ESTIMATES (I/L) except stevia (S).
Does not set or imply a selling price."""

# ---- 1. Founder-supplied panel (reported as Humantra's label; provenance unverified) ----
# name: (amount, unit, NRV% printed)
HUM = {
 "Vitamin C": (115, "mg", 143), "Vitamin B12": (130, "ug", 5200), "Potassium": (178, "mg", 8.9),
 "Chloride": (357, "mg", 44), "Calcium": (46, "mg", 5.8), "Phosphorus": (39, "mg", 5.6),
 "Magnesium": (26, "mg", 7.0), "Zinc": (2.7, "mg", 27), "Chromium": (55, "ug", 137), "Sodium": (231, "mg", 11),
}
print("== 1. Reference value implied by the printed NRV% (amount / %), no outside source needed ==")
for k, (a, u, p) in HUM.items():
    print(f"{k:12s} {a:>6} {u}  printed {p:>6}%  -> implied reference {a/(p/100):9.1f} {u}")

# ---- 2. ICMR-NIN 2020 values (nin.res.in short report; college-hosted copy of the same document) ----
# (male, female) RDA per day; AI/"recommended intake" for the rest; None = not specified by ICMR in the table read
ICMR = {
 "Vitamin C": (80, 65), "Vitamin B12": (2.2, 2.2), "Zinc": (17, 13), "Magnesium": (440, 370),
 "Calcium": (1000, 1000), "Phosphorus": (1000, 1000), "Potassium": (3500, 3500), "Sodium": (2000, 2000),
 "Chromium": (50, 50), "Chloride": (None, None), "Vitamin B6": (2.4, 1.9), "Niacin": (18, 14),
}
def pct(amount, key, sex):
    ref = ICMR[key][sex]
    return None if ref is None else 100.0 * amount / ref

HYD = {"Sodium": 304.8, "Chloride": 462.6, "Potassium": 200, "Magnesium": 250, "Calcium": 100,
       "Vitamin C": 65, "Niacin": 11, "Vitamin B6": 1.9}

def show(title, d):
    print(f"\n== {title}: % of ICMR-NIN 2020 value per stick (male / female) ==")
    for k, a in d.items():
        m, f = pct(a, k, 0), pct(a, k, 1)
        flag = "  <-- ABOVE 100%" if (f is not None and f > 100) or (m is not None and m > 100) else ""
        print(f"{k:12s} {a:>8} -> " + ("n/a (no ICMR value)" if m is None else f"{m:8.1f}% / {f:8.1f}%") + flag)

show("Humantra panel (founder photo)", {k: v[0] for k, v in HUM.items()})
show("HydraSalt (brand page, teardown 2026-12-06)", HYD)
print("\nB12 multiple of ICMR RDA (Humantra 130 ug / 2.2 ug): %.1fx" % (130/2.2))

# ---- 3. Lavan target (Option A, Indian-limit design) ----
OVERAGE = {"Vitamin C": 0.20, "Vitamin B12": 0.25}   # FSS HS/Nutra Regs 2016 Sch I Table C (% over label claim)
LABEL = {"Vitamin C": 54.0, "Vitamin B12": 1.7}
print("\n== 3a. Vitamin input vs the lowest ICMR RDA (cap = 1 RDA, reg 3(4)/6(2)(iii)) ==")
for k, lab in LABEL.items():
    inp = lab * (1 + OVERAGE[k]); cap = min(x for x in ICMR[k])
    print(f"{k}: label {lab} -> input with overage {inp:.2f} vs lowest RDA {cap} -> input = {100*inp/cap:.0f}% of RDA; label = {100*lab/cap:.0f}%")

# atomic weights
AW = {"Na":22.990,"K":39.098,"Mg":24.305,"Ca":40.078,"Zn":65.38,"Cl":35.45,"C":12.011,"H":1.008,"O":15.999}
def mw(f): return sum(AW[e]*n for e, n in f.items())
NaCl = mw({"Na":1,"Cl":1})
TSC  = mw({"Na":3,"C":6,"H":5+4,"O":7+2})          # trisodium citrate dihydrate Na3C6H5O7.2H2O
TKC  = mw({"K":3,"C":6,"H":5+2,"O":7+1})           # tripotassium citrate monohydrate K3C6H5O7.H2O
KCl  = mw({"K":1,"Cl":1})
ZnGl = mw({"Zn":1,"C":12,"H":22,"O":14})           # zinc gluconate anhydrous Zn(C6H11O7)2
frac = {"NaCl_Na":AW["Na"]/NaCl, "NaCl_Cl":AW["Cl"]/NaCl, "TSC_Na":3*AW["Na"]/TSC, "TKC_K":3*AW["K"]/TKC,
        "KCl_K":AW["K"]/KCl, "KCl_Cl":AW["Cl"]/KCl, "ZnGl_Zn":AW["Zn"]/ZnGl}
MG_CIT = 0.14   # ASSUMPTION (I,L): commercial magnesium citrate assays vary ~10-16% Mg; ask supplier
print("\n== 3b. Ingredient fractions from formulae ==")
for k, v in frac.items(): print(f"{k:8s} {v*100:6.2f}%")

target = {"Na":230.0, "K":180.0, "Mg":30.0, "Zn":2.7}
na_from_nacl = 170.0; na_from_tsc = target["Na"] - na_from_nacl
k_from_kcl = 70.0;   k_from_tkc = target["K"] - k_from_kcl
mass = {  # mg per stick
 "Sodium chloride": na_from_nacl/frac["NaCl_Na"],
 "Trisodium citrate dihydrate": na_from_tsc/frac["TSC_Na"],
 "Tripotassium citrate monohydrate": k_from_tkc/frac["TKC_K"],
 "Potassium chloride": k_from_kcl/frac["KCl_K"],
 "Magnesium citrate (14% Mg assumed)": target["Mg"]/MG_CIT,
 "Zinc gluconate": target["Zn"]/frac["ZnGl_Zn"],
 "L-ascorbic acid (input incl. overage)": LABEL["Vitamin C"]*1.20,
 "Cyanocobalamin 0.1% premix (input incl. overage)": LABEL["Vitamin B12"]*1.25/1000/0.001,  # ug -> mg of 0.1% premix
 "Steviol glycosides (assumed 10 mg, see 4)": 10.0,
}
chloride = mass["Sodium chloride"]*frac["NaCl_Cl"] + mass["Potassium chloride"]*frac["KCl_Cl"]
print("\n== 3c. Active ingredient mass per stick (mg) ==")
tot = 0
for k, v in mass.items(): print(f"{k:52s} {v:8.1f}"); tot += v
print(f"{'Sum of actives':52s} {tot:8.1f}")
print(f"Resulting chloride (reported, not a target): {chloride:.0f} mg")
FILL = {"Erythritol (carrier/bulk, GMP per Sch VE)": 1500.0, "Acidulant, placeholder until flavour stage": 400.0,
        "Flavour + fruit/veg powder placeholder": 500.0, "Anti-caking (silicon dioxide) placeholder": 40.0}
for k, v in FILL.items(): print(f"{k:52s} {v:8.1f}"); tot += v
print(f"{'ESTIMATED FILL WEIGHT (mg)':52s} {tot:8.1f}   (Humantra reported 3,900 mg; HydraSalt 6,000 mg)")

print("\n== 3d. Lavan target % of ICMR value (male/female) ==")
LAV = {"Sodium":230,"Potassium":180,"Magnesium":30,"Zinc":2.7,"Vitamin C":54,"Vitamin B12":1.7}
for k, a in LAV.items():
    print(f"{k:12s} {a:>6} -> {pct(a,k,0):6.1f}% / {pct(a,k,1):6.1f}%")
print("Chloride", round(chloride), "mg -> no ICMR value")

# ---- 4. Stevia ceiling arithmetic ----
print("\n== 4. Steviol glycoside ceiling by reading of the rule ==")
stick_kg = tot/1e6
print(f"Estimated stick = {tot/1000:.2f} g")
print(f"HS Sch VA 2,500 mg/kg, basis = powder as sold: {2500*stick_kg:.1f} mg per stick")
print(f"HS Sch VA 2,500 mg/kg, basis = steviol equivalents (conversion ~0.33-0.40 steviol per glycoside, I): {2500*stick_kg/0.40:.0f} to {2500*stick_kg/0.33:.0f} mg glycosides")
for ml in (250, 350, 500):
    print(f"Additives Regs 14.1.4 200 mg/kg steviol eq. (as consumed, {ml} ml ~ {ml} g): {200*ml/1000:.0f} mg steviol eq -> {200*ml/1000/0.40:.0f} to {200*ml/1000/0.33:.0f} mg glycosides")
for mg in (10, 30, 60):
    for sw in (200, 300):
        print(f"{mg} mg glycosides x {sw} sweetness = {mg*sw/1000:.1f} g sucrose-eq; per 250 ml = {mg*sw/1000/250*100:.2f} g/100 ml; per 400 ml = {mg*sw/1000/400*100:.2f} g/100 ml (sweetness factor I,M)")
print("Erythritol 1.5 g x 0.65 (I,M) =", round(1.5*0.65,2), "g sucrose-eq")

# ---- 5. Sodium concentration at serving volume ----
print("\n== 5. Sodium and chloride concentration by serving volume (230 mg Na) ==")
for ml in (250, 300, 350, 400, 500):
    na_mM = 230/AW["Na"]/ml*1000
    print(f"{ml} ml: Na {230/ml*1000:6.0f} mg/L = {na_mM:5.1f} mmol/L")

# ---- 6. Ingredient cost ESTIMATE (INR per kg low, high). All I/L except stevia (S: IndiaMART listings 2026-12-09, 97-99% Reb A) ----
PRICE = {
 "Sodium chloride": (15, 40), "Trisodium citrate dihydrate": (100, 200),
 "Tripotassium citrate monohydrate": (300, 600), "Potassium chloride": (50, 120),
 "Magnesium citrate (14% Mg assumed)": (400, 900), "Zinc gluconate": (1200, 2500),
 "L-ascorbic acid (input incl. overage)": (450, 800),
 "Cyanocobalamin 0.1% premix (input incl. overage)": (5000, 15000),
 "Steviol glycosides (assumed 10 mg, see 4)": (2000, 7200),
 "Erythritol (carrier/bulk, GMP per Sch VE)": (200, 400),
 "Acidulant, placeholder until flavour stage": (80, 150),
 "Anti-caking (silicon dioxide) placeholder": (150, 300),
}
allmass = dict(mass); allmass.update(FILL)
lo = hi = 0.0
print("\n== 6. Ingredient-only cost per stick (INR), flavour/colour/film/carton/conversion EXCLUDED ==")
for k, m in allmass.items():
    if k in PRICE:
        l, h = PRICE[k][0]*m/1e6, PRICE[k][1]*m/1e6
        lo += l; hi += h
        print(f"{k:52s} {m:8.1f} mg  INR {l:6.3f} - {h:6.3f}")
print(f"{'Option A ingredient subtotal':52s} INR {lo:.2f} - {hi:.2f}")
# Option B = remove vitamin C, B12, zinc (keep minerals, stevia, bulk)
rm = ["L-ascorbic acid (input incl. overage)","Cyanocobalamin 0.1% premix (input incl. overage)","Zinc gluconate"]
dl = sum(PRICE[k][0]*allmass[k]/1e6 for k in rm); dh = sum(PRICE[k][1]*allmass[k]/1e6 for k in rm)
print(f"Cost of the vitamin C + B12 + zinc add-on:  INR {dl:.2f} - {dh:.2f}")
print(f"Option B ingredient subtotal:              INR {lo-dl:.2f} - {hi-dh:.2f}")
# Chromium add-on, if founder wants parity: 40 ug as CrCl3.6H2O (Cr 19.5%) via 0.1% premix
cr_prem_mg = 40/1000/0.001
print(f"Chromium (40 ug) via 0.1% premix = {cr_prem_mg:.0f} mg premix; at INR 5,000-15,000/kg (I,L) = INR {5000*cr_prem_mg/1e6:.2f}-{15000*cr_prem_mg/1e6:.2f}")
