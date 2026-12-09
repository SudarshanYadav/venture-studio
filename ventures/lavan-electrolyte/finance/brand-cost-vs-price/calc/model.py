"""Cost-to-make vs selling price per serving, India electrolyte brands + Lavan options.
ALL competitor costs and margins are OUR ESTIMATES (desk, no quotes, no brand data).
Run: python3 -I model.py   -> prints all numbers, writes ../cost-vs-price.csv and ../cost-vs-price.html
Everything editable is in the INPUTS block. Rs = INR. Ranges are (low, high).
"""
import csv, os, html
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)

# ============================ INPUTS (edit here) ============================
GST = 0.18            # HSN 2106 / 21069050 drink mix: 18% per third-party tax sites (I, not confirmed by CBIC; ask the professional)
UAE_VAT = 0.05        # Humantra reference only (I)
COPACK_MARGIN = (0.15, 0.30)   # co-packer margin + QA/wastage on ingredients+conversion (E, no quote)
CHANNEL_FEE = (0.15, 0.30)     # marketplace/retail take for optional net-of-channel view (I, unverified)

# raw material Rs/kg (low, high). Source: humantra-class-brief.md section 5 (E, Low); stevia = IndiaMART snippet (S).
# Spot-check 2026-12-09 (IndiaMART/TradeIndia snippets, S): NaCl 18-40, K citrate 130, Mg citrate 230-380, vit C 200-300, erythritol 200-450,
# coconut water powder 320 (MOQ 100 kg). Brief ranges are at or above these, so they are not understated except where noted.
RM = {
 "NaCl": (15, 40), "trisodium citrate": (100, 200), "tripotassium citrate": (300, 600), "KCl": (50, 120),
 "Mg citrate (14% Mg)": (400, 900), "zinc gluconate": (1200, 2500), "ascorbic acid": (450, 800),
 "B12 0.1% premix": (5000, 15000), "steviol glycosides": (2000, 7200), "erythritol": (200, 400),
 "acidulant": (80, 150), "silicon dioxide": (150, 300), "flavour + fruit/veg powder": (300, 1200),
 "Ca citrate (21% Ca)": (250, 500), "coconut water powder": (250, 500), "citrulline malate": (2000, 4000),
 "soluble fibre": (200, 400), "amino blend": (1500, 3000), "taurine": (300, 600),
}
# item lists: (rm key, mg per serving)
A_LITE = [("NaCl",432.1),("trisodium citrate",255.8),("tripotassium citrate",304.2),("KCl",133.5),("Mg citrate (14% Mg)",214.3),
          ("zinc gluconate",18.8),("ascorbic acid",64.8),("B12 0.1% premix",2.1),("steviol glycosides",10),("erythritol",1500),
          ("acidulant",400),("silicon dioxide",40),("flavour + fruit/veg powder",500)]
B_OPT = [x for x in A_LITE if x[0] not in ("zinc gluconate","ascorbic acid","B12 0.1% premix")]
HYD_ITEMS = [("NaCl",780),("tripotassium citrate",555),("Mg citrate (14% Mg)",1790),("Ca citrate (21% Ca)",480),("ascorbic acid",75),
             ("coconut water powder",1107),("citrulline malate",100),("steviol glycosides",15),("erythritol",1100),("acidulant",300),
             ("flavour + fruit/veg powder",500)]       # E: built from HydraSalt's published mg (O); bulk balance is a guess
S6_ITEMS = [("NaCl",800),("tripotassium citrate",555),("Mg citrate (14% Mg)",430),("zinc gluconate",38),("soluble fibre",300),
            ("steviol glycosides",15),("erythritol",1800),("acidulant",250),("flavour + fruit/veg powder",500)]  # E: balance guess

def items_cost(items):
    return (sum(RM[k][0]*mg/1e6 for k,mg in items), sum(RM[k][1]*mg/1e6 for k,mg in items))
A_ING = items_cost(A_LITE); B_ING = items_cost(B_OPT)
ZV_BLEND = (A_ING[0]/3.8757*1000, A_ING[1]/3.8757*1000)   # Rs/kg cluster blend for zero-sugar vitamin stick, from A-lite per gram incl flavour
BLEND = {   # Rs/kg of finished powder, ingredients only, cluster estimates (E, Low)
 "ZV": ZV_BLEND, "SUGAR": (100, 260), "ORS": (90, 200), "EFF": (300, 600), "TUB": (250, 600)}

# Lavan scale inputs (packaging-formats.md section 00 and calc/packaging_costs.py; E, Low)
STICKS = 30
FILM = {1000: (0.25, 0.55), 5000: (0.20, 0.45)}      # Rs per stick printed laminate; 5,000 lower (E)
FILL = {1000: (0.6, 1.5),   5000: (0.45, 1.2)}       # Rs per stick fill and seal; 5,000 lower (E)
FILM_SETUP = (10000, 30000)  # one-off printed film cylinders / minimum run, whole run (E, no quote; packaging-formats lists film MOQ as Unknown)
UPLIFT = 1.15                # 30-stick carton blank vs 20-stick
CARTON = {  # (var_lo, var_hi, fixed_lo, fixed_hi) per carton (E)
 "GOOD tuck-end": (9,15,8000,15000), "BETTER textured+soft-touch+emboss": (18,30,20000,38000),
 "PREMIUM rigid drawer": (70,140,6000,15000)}
LAVAN_PRICE_PER_SERVING = 70          # founder's working price incl taxes (not a recommendation by us)
PRICE_SCENARIOS = [40, 50, 60, 70, 80, 100]   # incl-tax Rs per serving; "scenario, not a recommendation"
# ============================================================================

def carton_per_box(spec, q):
    vl, vh, fl, fh = CARTON[spec]
    if spec.startswith("PREMIUM"): up = 1.0      # script applies uplift to textured/GOOD only? rigid is quoted per piece; keep 1.0
    else: up = UPLIFT
    return (vl*up + fl/q, vh*up + fh/q)

def lavan_cost(ing, spec, q):
    tier = 1000 if q < 3000 else 5000
    film = FILM[tier]; fill = FILL[tier]
    conv_lo = film[0]+fill[0] + FILM_SETUP[0]/(q*STICKS); conv_hi = film[1]+fill[1] + FILM_SETUP[1]/(q*STICKS)
    cb = carton_per_box(spec, q); pack = (cb[0]/STICKS, cb[1]/STICKS)
    base_lo = ing[0]+0 ; base_hi = ing[1]
    cp_lo = (base_lo+conv_lo)*COPACK_MARGIN[0]; cp_hi = (base_hi+conv_hi)*COPACK_MARGIN[1]
    return dict(ing=ing, conv=(conv_lo,conv_hi), copack=(cp_lo,cp_hi), pack=pack,
                total=(ing[0]+conv_lo+cp_lo+pack[0], ing[1]+conv_hi+cp_hi+pack[1]))

# competitor rows: id -> dict. g unknown => assumed (flagged). basis: F=formula-based items, C=cluster blend
P = {}
def add(id, brand, product, basis, conf, price, gst, serving_g=None, items=None, blend=None, adders=(0,0), conv=(0,0), pack=(0,0), note="", flag=""):
    if items: ing = items_cost(items)
    else: ing = (BLEND[blend][0]*serving_g/1000 + adders[0], BLEND[blend][1]*serving_g/1000 + adders[1])
    cp = ((ing[0]+conv[0])*COPACK_MARGIN[0], (ing[1]+conv[1])*COPACK_MARGIN[1])
    tot = (ing[0]+conv[0]+cp[0]+pack[0], ing[1]+conv[1]+cp[1]+pack[1])
    P[id] = dict(id=id, brand=brand, product=product, basis=basis, conf=conf, price_lo=price[0], price_hi=price[1], gst=gst,
                 ing=ing, conv=conv, copack=cp, pack=pack, total=tot, note=note, flag=flag)
add("HYD","Wellbeing Nutrition","HydraSalt Cucumber Lemonade (15 sticks, 6 g)","F: HydraSalt published mg (O) + guessed bulk balance","Low",(42.6,53.3),GST,items=HYD_ITEMS,conv=(0.6,1.6),pack=(0.4,1.2))
add("S6","Supply6","Salts Lime (18 sticks, 4 g)","F: published Na/K/Mg/Zn (O) + guessed balance","Low",(23.72,26.69),GST,items=S6_ITEMS,conv=(0.5,1.3),pack=(0.3,1.0))
add("FUS","Fast&Up","Reload Salts+ Orange (sachet)","C: ZV minerals-led cluster, g assumed 4","Low",(30.6,32.4),GST,serving_g=4,blend="ZV",conv=(0.5,1.3),pack=(0.3,1.0),flag="serving_g assumed 4; mg not published")
add("CUR","Curiously +IVE","Electrolytes Lemonade+Guava (20 sticks, 4 g)","C: ZV cluster","Low",(37.45,49.95),GST,serving_g=4,blend="ZV",conv=(0.5,1.3),pack=(0.3,1.0))
add("SWT","Sweetmate","Electrolyte drink mix (5 g)","C: ZV cluster","Low",(16.3,26.65),GST,serving_g=5,blend="ZV",conv=(0.5,1.3),pack=(0.3,1.0),note="pack count conflicts on page (30 or 20) so low price may be per 30")
add("BRI","Briyo","Daylift (8 g, amino blend)","C: ZV cluster + amino blend 475 mg","Low",(48.7,60.5),GST,serving_g=8,blend="ZV",adders=(RM["amino blend"][0]*475/1e6,RM["amino blend"][1]*475/1e6),conv=(0.6,1.6),pack=(0.3,1.0))
add("WUP","What's Up Wellness","Daily electrolytes (g unknown)","C: ZV cluster + coconut powder","Low",(26.6,29.93),GST,serving_g=5,blend="ZV",adders=(RM["coconut water powder"][0]*1000/1e6,RM["coconut water powder"][1]*1000/1e6),conv=(0.5,1.3),pack=(0.3,1.0),flag="serving_g assumed 5; coconut powder 1 g assumed")
add("AQN","AQUON","Hydration sachet (g unknown, taurine)","C: ZV cluster + taurine 500 mg + 8 vitamins","Low",(45.0,49.83),GST,serving_g=5,blend="ZV",adders=(RM["taurine"][0]*500/1e6+0.1,RM["taurine"][1]*500/1e6+0.25),conv=(0.5,1.3),pack=(0.3,1.0),flag="serving_g assumed 5; vitamin adder 0.1-0.25 assumed")
add("FUT","Fast&Up","Reload effervescent tablet (4.05 g)","C: effervescent cluster","Low",(13.25,14.75),GST,serving_g=4.05,blend="EFF",conv=(0.7,1.4),pack=(0.3,0.8))
add("WSH","Wishnew Wellness","HydraFuel Orange (10 g, sugar based)","C: sugar cluster","Low",(24.0,28.92),GST,serving_g=10,blend="SUGAR",conv=(0.5,1.3),pack=(0.3,0.9))
add("PLX","Plix","Tender coconut premix (10 g)","C: sugar cluster + coconut concentrate","Low",(22.25,22.25),GST,serving_g=10,blend="SUGAR",adders=(0.3,0.8),conv=(0.5,1.3),pack=(0.3,0.9))
add("ENZ","Enerzal","Energy electrolyte powder (15 g, tub/pouch)","C: sugar cluster","Low",(6.0,6.0),GST,serving_g=15,blend="SUGAR",conv=(0.1,0.4),pack=(0.3,0.9),note="price is third-party computed, listing not opened")
add("LIV","Liquid I.V. (HUL)","Hydration Multiplier (16 g stick)","C: sugar cluster, US formula assumed","Low",(95.0,106.67),GST,serving_g=16,blend="SUGAR",adders=(0.3,0.9),conv=(0.8,2.0),pack=(0.5,1.5),note="India panel not opened; may be imported or locally made; cost basis unknown")
add("ELE","FDC","Electral powder (21.8 g, pharmacy ORS)","C: ORS cluster; medicinal product, comparator only","Low",(20.42,23.2),GST,serving_g=21.8,blend="ORS",conv=(0.5,1.2),pack=(0.1,0.4),note="medicinal product; GST may differ (not checked)")
add("EKI","Electrokind","Sachet 21.5 g (pharmacy ORS)","C: ORS cluster; same salts as Electral per S","Low",(17.3,22.07),GST,serving_g=21.5,blend="ORS",conv=(0.5,1.2),pack=(0.1,0.4),note="medicinal product; GST may differ (not checked)")
add("FAB","Glatt Wellness","Fabnergy (15 g)","C: ORS cluster","Low",(20.0,22.25),GST,serving_g=15,blend="ORS",conv=(0.4,1.1),pack=(0.2,0.6))
add("SHR","Sharrets Nutritions","Electrolytes powder, 200 g jar, 5 g scoop","C: tub cluster","Low",(37.4,39.4),GST,serving_g=5,blend="TUB",conv=(0.1,0.3),pack=(1.1,2.3))
P["ORS"] = dict(id="ORS", brand="Kenvue", product="ORSL Rehydrate 200 ml RTD", basis="C: RTD lump-sum guess (not powder)", conf="Very low",
   price_lo=39.48, price_hi=42.0, gst=GST, ing=(1.5,3.5), conv=(2.0,4.0), copack=((1.5+2.0)*COPACK_MARGIN[0],(3.5+4.0)*COPACK_MARGIN[1]),
   pack=(4.0,9.0), total=None, note="RTD liquid: bottle/carton dominates; not comparable to powder", flag="lump-sum guess")
P["ORS"]["total"] = tuple(P["ORS"]["ing"][i]+P["ORS"]["conv"][i]+P["ORS"]["copack"][i]+P["ORS"]["pack"][i] for i in (0,1))
# reference: Humantra (not India sold): ingredient cost built from panel (O) with India RM prices as a proxy; VAT 5% not GST
HUM_ITEMS = [("NaCl",250),("tripotassium citrate",490),("Mg citrate (14% Mg)",186),("zinc gluconate",19),("ascorbic acid",115),
             ("B12 0.1% premix",130),("steviol glycosides",15),("erythritol",1200),("acidulant",300),("flavour + fruit/veg powder",500)]
add("HUM","Humantra (reference, not India-sold)","Electrolyte stick 3.9 g (UK/UAE)","F: panel (O) priced at Indian RM prices as proxy","Very low",(106,133),UAE_VAT,items=HUM_ITEMS,conv=(0.6,1.5),pack=(0.5,2.0),note="Reference only: made abroad, VAT not GST; cost shown at Indian input prices as a proxy")

def mid(t): return (t[0]+t[1])/2
rows = []
for p in P.values():
    net_lo_price = p["price_lo"]/(1+p["gst"]); net_hi_price = p["price_hi"]/(1+p["gst"])
    c_lo, c_hi = p["total"]; c_mid = mid(p["total"])
    gm_lo = 1-c_hi/net_lo_price; gm_hi = 1-c_lo/net_lo_price; gm_mid = 1-c_mid/net_lo_price
    gm_mrp_mid = 1-c_mid/net_hi_price
    chn_lo = 1-c_hi/(net_lo_price*(1-CHANNEL_FEE[1])); chn_hi = 1-c_lo/(net_lo_price*(1-CHANNEL_FEE[0]))
    rows.append(dict(kind="competitor (OUR ESTIMATE)", id=p["id"], brand=p["brand"], product=p["product"], basis=p["basis"], confidence=p["conf"],
        price_lowest_incl_tax=p["price_lo"], price_mrp_basis_incl_tax=p["price_hi"], tax_rate=p["gst"], net_price=net_lo_price,
        ingredients_lo=p["ing"][0], ingredients_hi=p["ing"][1], conversion_lo=p["conv"][0], conversion_hi=p["conv"][1],
        copacker_lo=p["copack"][0], copacker_hi=p["copack"][1], pack_lo=p["pack"][0], pack_hi=p["pack"][1],
        cost_lo=c_lo, cost_mid=c_mid, cost_hi=c_hi, gm_lo=gm_lo, gm_mid=gm_mid, gm_hi=gm_hi, gm_at_mrp_mid=gm_mrp_mid,
        multiple_mid=net_lo_price/c_mid, gm_after_channel_lo=chn_lo, gm_after_channel_hi=chn_hi, note=(p["note"]+" "+p["flag"]).strip()))
lav_price = LAVAN_PRICE_PER_SERVING; lav_net = lav_price/(1+GST)
lav = []
def lavan_row(id, label, ing, spec, q):
    c = lavan_cost(ing, spec, q); lo, hi = c["total"]; m = (lo+hi)/2
    r = dict(kind="LAVAN option (founder working price Rs70)", id=id, brand="Lavan", product=label, basis="F: brief A-lite/B per-stick spec + packaging-formats ranges", confidence="Low",
        price_lowest_incl_tax=lav_price, price_mrp_basis_incl_tax=lav_price, tax_rate=GST, net_price=lav_net,
        ingredients_lo=ing[0], ingredients_hi=ing[1], conversion_lo=c["conv"][0], conversion_hi=c["conv"][1], copacker_lo=c["copack"][0], copacker_hi=c["copack"][1],
        pack_lo=c["pack"][0], pack_hi=c["pack"][1], cost_lo=lo, cost_mid=m, cost_hi=hi, gm_lo=1-hi/lav_net, gm_mid=1-m/lav_net, gm_hi=1-lo/lav_net,
        gm_at_mrp_mid=1-m/lav_net, multiple_mid=lav_net/m, gm_after_channel_lo=1-hi/(lav_net*(1-CHANNEL_FEE[1])), gm_after_channel_hi=1-lo/(lav_net*(1-CHANNEL_FEE[0])),
        note=f"{q} boxes ({q*STICKS} sticks), {spec}; flavour/colour placeholder included; excludes shipping, payment fees, one-off dev/testing/licence")
    rows.append(r); lav.append(r); return r
ING_A = (A_ING[0], A_ING[1]); ING_B = (B_ING[0], B_ING[1])
for lab, ing, tag in (("A-lite", ING_A, "LAV-A"), ("B (electrolytes only)", ING_B, "LAV-B")):
    for q in (1000, 5000):
        lavan_row(f"{tag}-{q}", f"{lab}, 30 sticks, BETTER carton, {q:,} boxes", ing, "BETTER textured+soft-touch+emboss", q)
lavan_row("LAV-A-1000-GOOD","A-lite, 30 sticks, GOOD carton, 1,000 boxes",ING_A,"GOOD tuck-end",1000)
lavan_row("LAV-A-1000-PREM","A-lite, 30 sticks, PREMIUM rigid, 1,000 boxes",ING_A,"PREMIUM rigid drawer",1000)

fields = list(rows[0].keys())
with open(os.path.join(OUT,"cost-vs-price.csv"),"w",newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
    for r in rows: w.writerow({k:(round(v,3) if isinstance(v,float) else v) for k,v in r.items()})

if __name__ == "__main__":
    print(f"A-lite ingredients (brief check, excl flavour): need 0.64-1.33 -> computed with flavour {A_ING[0]:.2f}-{A_ING[1]:.2f}; B {B_ING[0]:.2f}-{B_ING[1]:.2f}")
    a0 = items_cost([x for x in A_LITE if x[0]!="flavour + fruit/veg powder"]); b0 = items_cost([x for x in B_OPT if x[0]!="flavour + fruit/veg powder"])
    print(f"  excl flavour: A {a0[0]:.2f}-{a0[1]:.2f}  B {b0[0]:.2f}-{b0[1]:.2f}")
    print(f"ZV blend Rs/kg {ZV_BLEND[0]:.0f}-{ZV_BLEND[1]:.0f}; GST {GST:.0%}")
    print(f"\n{'id':16}{'price':>8}{'net':>7}{'cost lo-hi':>14}{'mid':>6}{'GM lo-hi':>14}{'GM mid':>8}{'x':>6}{'GM@MRP':>8}")
    for r in rows:
        print(f"{r['id']:16}{r['price_lowest_incl_tax']:8.2f}{r['net_price']:7.2f}{r['cost_lo']:7.2f}-{r['cost_hi']:5.2f}{r['cost_mid']:6.2f}"
              f"{r['gm_lo']*100:8.1f}-{r['gm_hi']*100:4.1f}%{r['gm_mid']*100:7.1f}%{r['multiple_mid']:6.1f}{r['gm_at_mrp_mid']*100:7.1f}%")
    print("\n== Lavan cost build per serving (Rs): ing | conv | copack | pack | total")
    for r in lav:
        print(f"{r['id']:18} ing {r['ingredients_lo']:.2f}-{r['ingredients_hi']:.2f} conv {r['conversion_lo']:.2f}-{r['conversion_hi']:.2f} copack {r['copacker_lo']:.2f}-{r['copacker_hi']:.2f} pack {r['pack_lo']:.2f}-{r['pack_hi']:.2f} total {r['cost_lo']:.2f}-{r['cost_hi']:.2f}; per box {r['cost_lo']*30:.0f}-{r['cost_hi']*30:.0f}; GP/box at Rs2100 (net {lav_net*30:.0f}) mid {(lav_net-r['cost_mid'])*30:.0f}")
    print("\n== Scale effect, A-lite BETTER, cost/serving lo-hi and Rs per box")
    for q in (500,1000,2000,5000):
        c = lavan_cost(ING_A,"BETTER textured+soft-touch+emboss",q); print(f"  {q:5} boxes: {c['total'][0]:.2f}-{c['total'][1]:.2f}/serving = Rs {c['total'][0]*30:.0f}-{c['total'][1]*30:.0f}/box (film setup share {FILM_SETUP[0]/(q*30):.2f}-{FILM_SETUP[1]/(q*30):.2f}/stick)")
    print("  note: 5,000 uses the 5,000 tier of film/fill inputs; 500 and 2,000 use the 1,000 tier.")
    print("\n== Lavan A-lite, BETTER, 1,000 boxes: margin at price scenarios (scenario, NOT a recommendation), GST 18%")
    c = lavan_cost(ING_A,"BETTER textured+soft-touch+emboss",1000)
    for pr in PRICE_SCENARIOS:
        n = pr/(1+GST); print(f"  Rs{pr}/serving (Rs{pr*30}/box): net {n:.2f}  GM {(1-c['total'][1]/n)*100:.1f}% to {(1-c['total'][0]/n)*100:.1f}%  gross profit/box mid Rs {(n-mid(c['total']))*30:.0f}")
    print("\n== GST sensitivity at Rs70 (A-lite BETTER 1,000, mid cost)")
    for g in (0.18,0.12,0.05,0.0):
        n = 70/(1+g); print(f"  GST {g:.0%}: net {n:.2f}  GM mid {(1-mid(c['total'])/n)*100:.1f}%")
    print("\n== Stress: cost multiple at which Lavan GM falls to 70 pct or 50 pct (A-lite BETTER 1,000, Rs70, net {:.2f})".format(lav_net))
    for tgt in (0.70,0.50):
        cmax = lav_net*(1-tgt); print(f"  GM {tgt:.0%}: cost/serving {cmax:.2f} = {cmax/mid(c['total']):.1f}x our mid ({mid(c['total']):.2f}), {cmax/c['total'][1]:.1f}x our high; Rs {cmax*30:.0f}/box")
    mid_comp = sorted(r['gm_mid'] for r in rows if r['kind'].startswith('comp') and r['id'] not in ('HUM',))
    print("  competitor est. GM mid, median %.0f%%, min %.0f%%, max %.0f%%" % (100*mid_comp[len(mid_comp)//2], 100*mid_comp[0], 100*mid_comp[-1]))
    # --- HTML
    def esc(s): return html.escape(str(s))
    import math
    ordr = sorted(rows, key=lambda r:(r['kind'].startswith('competitor'), -r['gm_mid']))
    ordr = [r for r in rows if r['kind'].startswith('LAVAN')][:4] + sorted([r for r in rows if r['kind'].startswith('comp')], key=lambda r:-r['net_price'])
    W=900; L=250; Rr=40; top=34; rh=22; xmin, xmax = 0.3, 120
    def X(v): return L + (math.log10(max(v,xmin))-math.log10(xmin))/(math.log10(xmax)-math.log10(xmin))*(W-L-Rr)
    svg=[f'<svg viewBox="0 0 {W} {top+rh*len(ordr)+40}" role="img" aria-label="Cost range bars versus net price per serving, log scale" style="width:100%;height:auto;min-width:640px">']
    for t in (0.5,1,2,5,10,20,50,100):
        svg.append(f'<line x1="{X(t):.1f}" x2="{X(t):.1f}" y1="{top-6}" y2="{top+rh*len(ordr)}" stroke="#ddd"/><text x="{X(t):.1f}" y="{top-12}" font-size="11" text-anchor="middle" fill="#555">{t:g}</text>')
    for i,r in enumerate(ordr):
        y=top+i*rh; isl=r['kind'].startswith('LAVAN'); col="#b45309" if isl else "#2b5f8a"
        if isl: svg.append(f'<rect x="0" y="{y-3}" width="{W}" height="{rh}" fill="#fff4dc"/>')
        lab=(("Lavan "+r['product'].split(", 30 sticks")[0]+", "+r['product'].split(", ")[-1]) if isl else (r['brand']+" "+r['id']))[:46]
        svg.append(f'<text x="6" y="{y+12}" font-size="12" fill="#222">{esc(lab)}</text>')
        svg.append(f'<rect x="{X(r["cost_lo"]):.1f}" y="{y+2}" width="{max(X(r["cost_hi"])-X(r["cost_lo"]),2):.1f}" height="12" fill="{col}" opacity=".85"><title>{esc(r["id"])} est. cost Rs {r["cost_lo"]:.2f}-{r["cost_hi"]:.2f}</title></rect>')
        nx=X(r['net_price']); svg.append(f'<path d="M{nx:.1f} {y+1} l6 7 l-6 7 l-6 -7z" fill="#111"><title>net price Rs {r["net_price"]:.2f}</title></path>')
    svg.append(f'<text x="6" y="{top+rh*len(ordr)+24}" font-size="12" fill="#333">Rs per serving, log scale. Bar = OUR ESTIMATED cost-to-make range. Black diamond = net price (lowest listed price, ex-tax).</text></svg>')
    th="<tr><th>Product</th><th>Lowest price incl. tax</th><th>Net ex-tax</th><th>Est. cost/serving (lo-hi)</th><th>Est. gross margin (lo-mid-hi)</th><th>Price-to-cost (mid)</th><th>Conf.</th></tr>"
    trs=[]
    for r in ordr:
        cls=' class="lav"' if r['kind'].startswith('LAVAN') else ''
        name=esc(r['brand']+": "+r['product'])
        trs.append(f"<tr{cls}><td>{name}</td><td>{r['price_lowest_incl_tax']:.2f}</td><td>{r['net_price']:.2f}</td><td>{r['cost_lo']:.2f} - {r['cost_hi']:.2f}</td><td>{r['gm_lo']*100:.0f}% / {r['gm_mid']*100:.0f}% / {r['gm_hi']*100:.0f}%</td><td>{r['multiple_mid']:.1f}x</td><td>{esc(r['confidence'])}</td></tr>")
    page=f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Cost to make vs selling price per serving (estimates)</title>
<style>body{{font:15px/1.5 system-ui,sans-serif;margin:0;padding:16px;max-width:1000px;margin-inline:auto;color:#222}}h1{{font-size:20px}}.warn{{background:#fff4dc;border-left:4px solid #b45309;padding:8px 12px;margin:12px 0}}
.scroll{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;font-size:13px}}th,td{{border-bottom:1px solid #ddd;padding:5px 7px;text-align:left}}th{{background:#f2f2f2}}tr.lav td{{background:#fff4dc;font-weight:600}}p.s{{font-size:12px;color:#555}}</style></head><body>
<h1>Cost to make vs selling price per serving, India electrolyte brands</h1>
<div class="warn"><b>All competitor costs and margins are OUR ESTIMATES</b> built from published ingredients, bulk raw-material listings and cluster assumptions. No brand or co-packer data. They are not facts about any brand. Lavan rows use the founder's working price of Rs 70 per serving (Rs 2,100 per 30, incl. tax); the price is the founder's decision. Date 2026-12-09. Confidence Low throughout.</div>
<h2>Chart</h2><div class="scroll">{''.join(svg)}</div>
<h2>Table</h2><div class="scroll"><table>{th}{''.join(trs)}</table></div>
<p class="s">Net price = lowest listed price incl. tax divided by (1 + tax rate); 18% assumed (HSN 2106, third-party tax sites, not confirmed; UAE VAT 5% for the reference row). Gross margin = 1 - cost / net price, before shipping, payment fees, marketing and channel take. Cost = ingredients + conversion + co-packer margin (15-30%) + pack. Lavan cost excludes one-off development, testing and licence fees. Full method and numbers: REPORT.md and calc/model.py.</p></body></html>"""
    open(os.path.join(OUT,"cost-vs-price.html"),"w").write(page)
    print("\nwrote csv and html")
