"""Packaging cost model for Lavan (placeholder). All rupee inputs are ESTIMATES unless noted.
Price is not set here. Run: python3 packaging_costs.py"""
# ---- geometry (provisional: art/renders/pack-assumptions.md) ----
W, H, D = 81, 114, 46            # mm carton
SW, SL, ST = 32, 108, 3.6        # mm stick flat size, filled thickness

def carton_geometry(n_sticks, cols=2):
    rows = -(-n_sticks // cols)                    # sticks per column
    depth = rows * 4.0 + 6                         # ~4 mm pitch per stick + 6 mm clearance
    w = cols * SW + 17                             # 2 cols: 64+17=81 matches the AD size
    h = SL + 6
    surf = 2 * (w*h + w*depth + h*depth) / 100     # cm2, total surface
    front = w*h/100
    flat = (2*(w+depth) + 15) * (h + 2*depth + 25) / 100 # rough flat blank incl. tucks/glue flap, cm2 (blank bounding box)
    return dict(n=n_sticks, w=w, h=h, d=round(depth), front_cm2=round(front,1),
                surface_cm2=round(surf), blank_cm2=round(flat))

print("== Carton geometry by count (2 columns, upright) ==")
for n in (10, 15, 20, 30):
    print(carton_geometry(n))

print("\n== Stick film per stick (arithmetic; Rs/kg are ESTIMATES) ==")
web_w, web_l = 2*SW + 10, SL + 0   # folded web: two faces + fin seal 10 mm; length = stick length
area_m2 = web_w*web_l/1e6
gsm = 12*1.40 + 7*2.70 + 30*0.92 + 2*3.5      # PET12um, Al7um, PE30um, 2 adhesive layers ~3.5 g/m2
print(f"web {web_w}x{web_l} mm = {area_m2*1e4:.1f} cm2; laminate ~{gsm:.0f} g/m2 -> {area_m2*gsm:.2f} g film/stick")
for rs_kg in (400, 600, 900):
    print(f"  film at Rs {rs_kg}/kg printed (est): Rs {area_m2*gsm/1000*rs_kg:.2f} per stick")

print("\n== Carton unit cost = variable + fixed/qty (ALL ESTIMATES, Rs) ==")
# name: (var_low, var_high, fixed_low, fixed_high, notes)
specs = {
 "GOOD  tuck-end carton, 350gsm, offset, matte lam":         (9, 15, 8000, 15000),
 "BETTER textured board, 2 spot + soft-touch + blind emboss": (18, 30, 20000, 38000),
 "PREMIUM rigid 2-piece drawer, wrap print + EVA insert":     (70, 140, 6000, 15000),
 "ALT paper tube 60x110, printed wrap, lid (laminated)":      (30, 70, 5000, 12000),
 "ALT digital-print carton (no plates), matte lam":           (18, 40, 1500, 4000),
}
qtys = (500, 1000, 2000)
carton = {}
for k, (vl, vh, fl, fh) in specs.items():
    row = []
    for q in qtys:
        lo = vl + fl/q; hi = vh + fh/q
        row.append((lo, hi)); 
    carton[k] = row
    print(k)
    print("   " + " | ".join(f"{q}: Rs {lo:.0f}-{hi:.0f}" for q,(lo,hi) in zip(qtys,row)))

print("\n== Per 20-pack added cost vs GOOD at 1,000 units (mid-points) ==")
mid = lambda r: (r[0]+r[1])/2
base = mid(carton["GOOD  tuck-end carton, 350gsm, offset, matte lam"][1])
for k, r in carton.items():
    print(f"{k[:7]}: mid Rs {mid(r[1]):.0f}  delta vs GOOD Rs {mid(r[1])-base:+.0f}")

print("\n== Stick pack + fill est. per stick, Rs (film 0.25-0.55 est + fill/seal 0.6-1.5 est + generic film band) ==")
for n in (10,15,20,30):
    lo, hi = n*(0.25+0.6), n*(0.55+1.5)
    print(f"{n} sticks: Rs {lo:.0f}-{hi:.0f} stick film+fill per pack (excl. powder)")

print("\n== Courier weight per pack (powder 5 g, film 0.6 g, carton ~25-35 g) ==")
for n in (10,15,20,30):
    g = n*(5+0.6)
    print(f"{n}: contents {g:.0f} g; with GOOD carton ~{g+30:.0f} g; with rigid ~{g+120:.0f} g")

print("\n== CAC link: BRIEF.md: profit/order Rs 269, max CAC Rs 437 (superseded Rs 599 price) ==")
ratio = 437/269
print(f"implied max-CAC / profit ratio = {ratio:.2f}: each +Rs 10 of unit cost -> -Rs 10 profit/order, ~-Rs {10*ratio:.0f} max CAC (derived; model is the finance-analyst's)")
for k, r in carton.items():
    d = mid(r[1]) - base
    print(f"{k[:7]}: +Rs {d:.0f}/order vs GOOD -> max CAC LOWER by about Rs {d*ratio:.0f}")

print("\n== Print-run waste: sheets overage, assumed 8% make-ready spoilage ==")
for q in qtys: print(q, "order incl 8% make-ready spoilage ->", round(q*1.08))

# ================= 30-STICK BASIS (founder decision 2026-12-08) =================
print("\n\n===== 30-STICK BASIS: carton 81x114x66 mm; working price Rs 2,100 incl taxes (founder-set; 70 x 30) =====")
UPLIFT = 1.15   # E: blank area 837 vs 621 cm2 (+35%); board is about half of variable cost -> ~+15% on variable
PRICE = 2100
stick_lo, stick_hi = 30*(0.25+0.6), 30*(0.55+1.5)
print(f"stick film+fill for 30: Rs {stick_lo:.0f}-{stick_hi:.0f} (mid {(stick_lo+stick_hi)/2:.0f})")
shipper = (10, 25)   # E corrugated mailer per order
for k, (vl, vh, fl, fh) in specs.items():
    for q in qtys:
        lo = vl*UPLIFT + fl/q; hi = vh*UPLIFT + fh/q
        tot_lo, tot_hi = lo+stick_lo, hi+stick_hi
        print(f"{k[:40]:40s} q={q:5d} carton Rs {lo:5.0f}-{hi:5.0f} | + sticks = Rs {tot_lo:4.0f}-{tot_hi:4.0f} | % of price {100*tot_lo/PRICE:4.1f}-{100*tot_hi/PRICE:4.1f}% (mid {100*(tot_lo+tot_hi)/2/PRICE:4.1f}%)")
print(f"outer shipper est Rs {shipper[0]}-{shipper[1]} = {100*shipper[0]/PRICE:.1f}-{100*shipper[1]/PRICE:.1f}% of price")
print("check: 70*30 =", 70*30)
