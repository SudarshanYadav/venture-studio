"""Price ladder (Rs per serving, tax-inclusive as displayed) and discount depth for India electrolyte / hydration powders and tablets.
Data: brand sites and Flipkart listings opened 2026-11-29 (see REPORT section 4 for links), 1mg Electral page, one BigBasket snippet.
Run: python3 -I calc/price_ladder.py > calc/price_ladder_output.txt   (from research/)"""
import json, os, re, statistics
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
# (name, format, selling price Rs, MRP Rs or None, servings in pack, serving size note, sugar note, tag)  tag: O opened, S snippet
LADDER = [
 ("Electral 4.4 g sachet (1mg)",               "sachet, ORS-type", 4.68, None, 1, "4.4 g", "drug-licensed ORS-type", "O"),
 ("Glucon-D Tangy Orange 450 g (Flipkart)",    "powder tub, sugar", 163, 215, 18, "assumed 25 g serving (ASSUMPTION: label not read)", "about 91 g sugar per 100 g", "O"),
 ("Cipla Prolyte ORS 21 g x 40 (Flipkart)",    "sachet, ORS",      620, 1200, 40, "21 g", "glucose-based ORS", "O"),
 ("MuscleBlaze Hydr8 tablets x 20 (Flipkart)", "effervescent tablet", 199, 249, 20, "1 tablet", "n/a (not read)", "O"),
 ("Diet Gear tablets x 20 (Flipkart)",         "effervescent tablet", 204, 1099, 20, "1 tablet", "zero sugar claim", "O"),
 ("Wellversed OSMO jar 270 g (Flipkart)",      "powder jar",        429, 599, 45, "6 g (270 g / 45 servings)", "zero sugar; sucralose + Ace-K", "O"),
 ("PII Electrolyte x 30 sachets (Flipkart)",   "sachet",            384, 700, 30, "sachet", "label not read (image)", "O"),
 ("Wellversed OSMO 30 sachets (brand site)",   "sachet",            389, 599, 30, "sachet", "zero sugar; sucralose + Ace-K", "O"),
 ("Fast&Up Reload tablets x 20 (Flipkart)",    "effervescent tablet", 259, 265, 20, "1 tablet", "low sugar (about 1.2 g)", "O"),
 ("sainebio Nano 18 x 16 g (Flipkart)",        "sachet",            340, 1199, 18, "16 g", "contains sugar (reviewer)", "O"),
 ("Supply6 Salts x 18 (Flipkart)",             "sachet",            466, 540, 18, "sachet", "added sugar 0 g", "O"),
 ("Nutriburst Advanced 16 x 5 g (Flipkart)",   "sachet",            458, 549, 16, "5 g", "not read", "O"),
 ("What's Up Wellness 2 x 15 (Flipkart)",      "sachet",            759, 898, 30, "sachet", "zero added sugar", "O"),
 ("Fast&Up Reload Zero sticks x 15 (brand)",   "stick pack",        449, 499, 15, "stick", "zero sugar; sucralose", "O"),
 ("Unived Daily Hydration x 20 (brand)",       "sachet",            600, 600, 20, "about 28 g", "dextrose 22 g per sachet", "O"),
 ("Dr. Morepen Hydrolyte x 10 (Flipkart)",     "sachet",            314, 499, 10, "8.8 g", "not read", "O"),
 ("Gatorade Sports Powder 5 x 25 g (BigBasket)", "sachet, sugar",   199, None, 5, "25 g", "sugar-based", "S"),
 ("UP&RUN Advance x 15 (brand)",               "sachet",            599, 599, 15, "6 g", "zero sugar; stevia", "O"),
 ("Wellbeing Hydrasalt x 15 (brand)",          "sachet",            639, 799, 15, "6 g", "zero sugar; stevia", "O"),
 ("LAVAN (proposed) 20 sachets at Rs 599",     "sachet",            599, None, 20, "sachet", "to be decided", "-"),
]
rows = sorted(((n, f, p / s, p, m, s, sz, su, t) for n, f, p, m, s, sz, su, t in LADDER), key=lambda x: x[2])
print("== Price per serving ladder (low to high), tax-inclusive ==")
print(f"{'Rs/serv':>8s} | {'pack price':>10s} | {'MRP':>6s} | {'disc%':>5s} | {'n':>3s} | product | format | sugar/sweetener | tag")
for n, f, ps, p, m, s, sz, su, t in rows:
    d = f"{100*(m-p)/m:5.0f}" if m else "    -"
    print(f"{ps:8.1f} | {p:10.0f} | {m if m else '-':>6} | {d} | {s:3d} | {n} | {f} | {su} | {t}")
sugar_free = [r for r in rows if re.search(r"zero|added sugar 0 g|stevia|sucralose|low sugar", r[7], re.I) and r[0].split()[0] != "LAVAN"]
ps = [r[2] for r in sugar_free]
print(f"\nSugar-free or low-sugar sachet/tablet/stick products in the ladder: n={len(ps)}; Rs/serving min {min(ps):.1f}, median {statistics.median(ps):.1f}, max {max(ps):.1f}")
print("Premium zero-sugar sachets with natural sweetener (stevia): UP&RUN Rs 39.9, Hydrasalt Rs 42.6 -> Lavan at Rs 29.95 is 25-30% below them and 2.3x Wellversed (Rs 13).")

# Discount depth over ALL electrolyte-type Flipkart search listings parsed on 2026-11-29 (selling price vs MRP shown by Flipkart)
L = json.load(open(os.path.join(R, "raw/flipkart/2026-11-29/search-listings-parsed.json")))
kw = re.compile(r"electro|hydrat|\bors\b|reload|salts|isotonic", re.I)
d = []
for r in L:
    if r["vert"] and re.search(r"Hydra|Electro|Energy|Sport|Allopathy|Nutri|Health|Vitamin", r["vert"]) and kw.search((r["title"] or "") + (r["sub"] or "")) and r["price"] and r["mrp"]:
        d.append(100 * (r["mrp"][0] - r["price"][0]) / r["mrp"][0])
print(f"\nFlipkart discount depth (selling price vs MRP shown) over {len(d)} electrolyte-type listings: median {statistics.median(d):.0f}%, p25 {statistics.quantiles(d, n=4)[0]:.0f}%, p75 {statistics.quantiles(d, n=4)[2]:.0f}%")
print("Implication: MRPs are inflated; a Rs 599 'MRP' with a sale price below it is the market norm. Prices shown to customers must be tax-inclusive and not exceed MRP (Legal Metrology).")
