import csv, os, statistics as st
here=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(os.path.join(here,"..","comparison.csv"),encoding="utf-8")))
def num(x):
    try: return float(x)
    except: return None
NA,K=22.990,39.098
print("== Electral/Electrokind ion arithmetic (g of salt -> mg of ion) ==")
nacl=2600*22.990/58.443; cit_di=2900*3*22.990/294.10; cit_an=2900*3*22.990/258.07
kcl=1500*39.098/74.551
cl=2600*35.45/58.443+1500*35.45/74.551
print(f"Na from NaCl 2.6 g = {nacl:.0f} mg; Na from trisodium citrate dihydrate 2.9 g = {cit_di:.0f} mg (anhydrous {cit_an:.0f} mg)")
print(f"Na total = {nacl+cit_di:.0f} to {nacl+cit_an:.0f} mg; K from KCl 1.5 g = {kcl:.0f} mg; Cl = {cl:.0f} mg")
print("== Supply6: 800 mg NaCl ->", f"Na {800*22.990/58.443:.0f} mg, Cl {800*35.45/58.443:.0f} mg")
print("== Enerzal check: 15 g x 950/100 =", 15*9.5, "mg Na; sugar 15 g x 69% =", 15*.69, "g")
print("== Our targets: Na 230, K 180 -> Na:K mass", round(230/180,2),"molar", round((230/NA)/(180/K),2))
print()
print(f"{'id':8}{'Na':>8}{'K':>6}{'Mg':>6}{'Na:K m':>8}{'Na:K mol':>9}{'Na+K+Mg':>8}{'Na/100ml':>9}{'Rs/serv lo':>11}{'Rs per 100mg Na':>16}")
for r in rows:
    na,k,mg=num(r["na_mg"]),num(r["k_mg"]),num(r["mg_mg"]); w=num(r["water_ml"]); p=num(r["price_low_inr"])
    ratio=na/k if na and k else None; mol=(na/NA)/(k/K) if na and k else None
    tot=na+k+(mg or 0) if na and k else None
    n100=na/w*100 if na and w else None
    pp=p/(na/100) if na and p else None
    f=lambda v,d=2:"" if v is None else f"{v:.{d}f}"
    print(f"{r['id']:8}{f(na,0):>8}{f(k,0):>6}{f(mg,0):>6}{f(ratio):>8}{f(mol):>9}{f(tot,0):>8}{f(n100,0):>9}{f(p):>11}{f(pp):>16}")
print()
pub=[r["id"] for r in rows if r["id"]!="REF-HUM" and num(r["na_mg"]) and num(r["k_mg"])]
print("India rows:",len([r for r in rows if r['id']!='REF-HUM']),"| with numeric Na and K:",len(pub),pub)
glu=[r["id"] for r in rows if r["id"]!="REF-HUM" and r["india_sold"].startswith("Y") and r["mg_published"].startswith("N")]
print("India rows with mg NOT published on opened page:",len(glu),glu)
vit=[r["id"] for r in rows if r["id"]!="REF-HUM" and r["vitamins"] and r["vitamins"].lower() not in ("none","none listed")]
print("India rows with vitamins listed:",len(vit),vit)
stev=[r["id"] for r in rows if "stevi" in r["sweetener"].lower()]
suc=[r["id"] for r in rows if "955" in r["sweetener"]]
print("stevia:",stev,"| INS 955 (sucralose):",suc)
ery=[r["id"] for r in rows if "erythritol" in (r["sweetener"]+r["other_actives"]+r["notes"]).lower()]
print("erythritol seen:",ery)
cats=[r["id"] for r in rows if "health supp" in r["fssai_category_visible"].lower() or "nutraceutical" in r["fssai_category_visible"].lower()]
print("rows printing 'Health Supplement'/'Nutraceutical' on page text:",cats)
nm=[r["id"] for r in rows if "not for medic" in r["fssai_category_visible"].lower()]
print("rows with 'not for medicinal use' on page:",nm)
sticks=[r for r in rows if r["india_sold"].startswith("Y") and r["format"] in("stick","sachet") and num(r["price_low_inr"]) and "ORS" not in r["cluster"]]
ps=sorted((num(r["price_low_inr"]),r["id"]) for r in sticks)
print("Daily stick/sachet price per serving (low), sorted:",ps)

daily=[r for r in rows if r["id"]!="REF-HUM" and "ORS-style" not in r["cluster"] and "RTD" not in r["cluster"]]
dn=[r["id"] for r in daily if num(r["na_mg"]) and num(r["k_mg"])]
print("Daily stick/tablet/tub India rows:",len(daily),"| printing numeric Na and K on opened page:",len(dn),dn)
