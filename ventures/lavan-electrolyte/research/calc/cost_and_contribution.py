"""Lavan: landed cost per 20-sachet pack (low / base / high), contribution per order at several prices,
max affordable CAC and GO bar. Run: python3 -I cost_and_contribution.py > cost_and_contribution_output.txt
All inputs are ASSUMPTIONS unless a source is named; sources are in the REPORT section 8 and raw/cost/2026-11-29.
Currency INR. Studio FX Rs 85/USD. Prices are tax-inclusive as shown to customers (Legal Metrology Rule 2(m)).
Method follows ventures/mrudu-shower-softener/finance/unit-economics.md (max CAC = P1 + 25% of 12-month repeat profit,
GO = 70% of max CAC) so numbers are comparable with the finance model."""

SACHETS = 20

# ---- per-sachet cost build (Rs per sachet) -----------------------------------------------------------------
# Ingredient anchors (IndiaMART directory listings opened 2026-11-29, Low confidence, bulk-lot prices, ex-tax):
#   NaCl Rs 4.5-45/kg; KCl Rs 25-250/kg (cluster 30-60); Na citrate Rs 70-205/kg (cluster 75-100);
#   Mg citrate Rs 225-900/kg; citric acid Rs 60-120/kg; dextrose Rs 45-80/kg; stevia powder Rs 120-2,500/kg.
# Small custom lots cost more than bulk listings, so ingredient case values below are 3-5x the bulk arithmetic.
# Formula used for the arithmetic check (ASSUMPTION, 4.0 g fill): 500 mg Na, 200 mg K, 50 mg Mg, citric acid, flavour, stevia, dextrose bulk.
def bulk_arithmetic():
    kg = lambda g, price: g / 1000 * price
    rows = [
        ("NaCl 0.7 g @ Rs 10/kg", kg(0.7, 10)),
        ("Na citrate 0.8 g @ Rs 90/kg", kg(0.8, 90)),
        ("KCl 0.38 g @ Rs 60/kg", kg(0.38, 60)),
        ("Mg citrate 0.31 g @ Rs 500/kg", kg(0.31, 500)),
        ("Citric acid 0.6 g @ Rs 90/kg", kg(0.6, 90)),
        ("Natural flavour 0.15 g @ Rs 3,000/kg (ASSUMPTION; flavour house price not found)", kg(0.15, 3000)),
        ("Stevia 0.02 g @ Rs 2,500/kg", kg(0.02, 2500)),
        ("Dextrose 1.0 g @ Rs 60/kg", kg(1.0, 60)),
    ]
    return rows

CASES = {
    #            ingredients, film/stick pack, fill+blend+QC (co-packer conversion), per-pack carton, per-pack outer/label/insert
    "low":  dict(ingr=1.5, film=0.8, conv=1.0, carton=6.0,  other=2.0),
    "base": dict(ingr=3.0, film=1.2, conv=2.0, carton=10.0, other=4.0),
    "high": dict(ingr=6.0, film=2.0, conv=3.5, carton=15.0, other=6.0),
}
def landed(c):
    return SACHETS * (c["ingr"] + c["film"] + c["conv"]) + c["carton"] + c["other"]

# ---- order-level costs (ASSUMPTIONS; prepaid only per studio rule) ------------------------------------------
SHIP = {"low": 45, "base": 65, "high": 90}      # Rs per order, ~150 g parcel, surface/air-lite aggregator, no COD; no source opened -> Unknown/Low
PACK_PICK = {"low": 8, "base": 12, "high": 18}  # Rs mailer + pick/pack
PAY_FEE = 0.02 * 1.18                           # 2% gateway fee + 18% GST on the fee (ASSUMPTION; Razorpay standard rate not re-opened)
RETURNS = {"low": 0.03, "base": 0.06, "high": 0.10}  # share of price lost to returns/RTO/damage on prepaid (ASSUMPTION)
GST_SCEN = {"5% (HSN 2106, powder mix; Notif 9/2025 Sch I as amended)": 0.05, "18% (if reclassified)": 0.18, "40% (if treated as Ch.22 beverage)": 0.40}

def contribution(price, case, gst):
    net = price / (1 + gst)
    cost = landed(CASES[case])
    return net - cost - SHIP[case] - PACK_PICK[case] - price * PAY_FEE - price * RETURNS[case]

def bars(p1, repeat_share=0.25, repeats_per_year=2.5):
    max_cac = p1 + p1 * repeats_per_year * repeat_share   # repeat profit/order = P1 (finance model convention)
    return max_cac, 0.70 * max_cac

if __name__ == "__main__":
    print("== 1. Bulk-price arithmetic for ingredients per sachet (ASSUMED 4.0 g formula, bulk listings) ==")
    tot = 0
    for n, v in bulk_arithmetic():
        print(f"  {n:<85s} Rs {v:6.3f}"); tot += v
    print(f"  Bulk-arithmetic total per sachet: Rs {tot:.2f} (small-lot cases below use Rs 1.5 / 3 / 6 to allow lot-size premiums and wastage)\n")

    print("== 2. Landed cost per 20-sachet pack ==")
    for k, c in CASES.items():
        print(f"  {k:<5s} ingredients {c['ingr']}, film {c['film']}, conversion {c['conv']} per sachet; carton {c['carton']}, other {c['other']} per pack -> Rs {landed(c):6.1f} per pack = Rs {landed(c)/SACHETS:5.2f} per sachet")
    print("  Finance placeholder: Rs 180 landed per pack (unit-economics.md section 1)\n")

    print("== 3. Contribution per order (P1, before ad spend) by price and GST scenario ==")
    print("  Prepaid only. Shipping+packing+gateway+returns per order as assumed above. Price is tax-inclusive.")
    for gname, g in GST_SCEN.items():
        print(f"\n  GST scenario: {gname}")
        print(f"  {'price':>6s} | {'low':>8s} {'base':>8s} {'high':>8s} | base margin % of price | base max CAC / GO bar")
        for price in (399, 449, 499, 549, 599, 649, 699, 799):
            p = {k: contribution(price, k, g) for k in CASES}
            mc, go = bars(p["base"])
            print(f"  {price:>6d} | {p['low']:8.0f} {p['base']:8.0f} {p['high']:8.0f} | {100*p['base']/price:8.1f}%             | {mc:7.0f} / {go:6.0f}")

    print("\n== 4. Max CAC and GO bar at Rs 599, 5% GST, by cost case ==")
    for k in CASES:
        p1 = contribution(599, k, 0.05); mc, go = bars(p1)
        print(f"  {k:<5s} P1 Rs {p1:6.0f} ({100*p1/599:4.1f}% of price)  max CAC Rs {mc:6.0f}  GO bar Rs {go:6.0f}")
    print("\n  Same at 18% GST (finance-model basis):")
    for k in CASES:
        p1 = contribution(599, k, 0.18); mc, go = bars(p1)
        print(f"  {k:<5s} P1 Rs {p1:6.0f} ({100*p1/599:4.1f}% of price)  max CAC Rs {mc:6.0f}  GO bar Rs {go:6.0f}")

    print("\n== 5. Competitor price per serving anchor (tax-incl., from REPORT section 5) ==")
    for n, price, s in [("Wellversed OSMO 30 sachets", 389, 30), ("Supply6 18 sachets (Flipkart)", 466, 18), ("Fast&Up Reload sticks 15", 449, 15),
                        ("Unived Daily Hydration 20 sachets", 600, 20), ("UP&RUN 15 sachets", 599, 15), ("Hydrasalt 15 sachets", 639, 15),
                        ("Electral 4.4 g sachet (1mg)", 4.68, 1), ("Lavan at Rs 599 / 20", 599, 20)]:
        print(f"  {n:<38s} Rs {price/s:6.2f} per serving")

    print("\n== 6. First-inventory outlay vs kill criterion 2 (inventory + licences < 35% of Rs 8.5 lakh = Rs 2.98 lakh before demand is proven) ==")
    ONE_OFF = {"low": 25000, "base": 45000, "high": 80000}   # ASSUMPTION: lab tests (nutrient, micro, shelf-life), label design/print setup, FSSAI Relabeller licence (Rs 100-7,500/yr per FoSCoS guide), GST registration help
    for packs in (500, 1000, 2000, 3000):
        line = f"  {packs:>5d} packs: "
        for k in CASES:
            tot = packs * landed(CASES[k]) + ONE_OFF[k]
            line += f"{k} Rs {tot/1e5:5.2f} lakh ({100*tot/850000:4.1f}% of budget)   "
        print(line)
    print("  MOQ per flavour at a co-packer is UNKNOWN (no public quote). Rs 1,000 packs = 20,000 sachets; a smoke test should buy no inventory until paid pre-orders clear.")

    print("\n== 7. What a bulk-powder MOQ would mean (Merit Healthcare IndiaMART listing, 2026-11-29: C-Jal electrolyte powder, MOQ 300-500 kg, Rs 120/kg, ex-tax; generic energy powder, NOT our formula) ==")
    for kg in (300, 500):
        for fill_g in (4.0, 6.0):
            sachets = kg * 1000 / fill_g; packs = sachets / SACHETS
            print(f"  MOQ {kg} kg at {fill_g} g fill = {sachets:,.0f} sachets = {packs:,.0f} packs; at base landed Rs {landed(CASES['base']):.0f}/pack = Rs {packs*landed(CASES['base'])/1e5:5.1f} lakh = {100*packs*landed(CASES['base'])/850000:4.0f}% of the Rs 8.5 lakh budget")
    print("  A bulk MOQ of that size fails kill criterion 2 (35% of budget) by itself; the plan must find a co-packer or pre-mix supplier with a pack-level MOQ of about 1,000 packs (20,000 sachets) or accept a smaller first flavour run.")

    print("\n== 8. Variants (5% GST, prepaid, base shipping etc. as above; 30-sachet carton +Rs 3) ==")
    def contribution_n(n, price, case, gst=0.05):
        c = dict(CASES[case]); c["carton"] += 3 * (n - 20) / 10
        landed_n = n * (c["ingr"] + c["film"] + c["conv"]) + c["carton"] + c["other"]
        return price / (1 + gst) - landed_n - SHIP[case] - PACK_PICK[case] - price * PAY_FEE - price * RETURNS[case]
    for n, price in [(20, 259), (20, 299), (20, 349), (30, 449), (30, 499), (30, 599), (20, 599)]:
        v = {k: round(contribution_n(n, price, k)) for k in CASES}
        mc, go = bars(contribution_n(n, price, "base"))
        print(f"  {n} sachets at Rs {price} (Rs {price/n:5.1f} a serving): P1 low {v['low']:5d} base {v['base']:5d} high {v['high']:5d}; base max CAC Rs {mc:5.0f}, GO bar Rs {go:5.0f}")

    base_ = 599 / 1.05 - SHIP["base"] - PACK_PICK["base"] - 599 * PAY_FEE - 599 * RETURNS["base"]
    print(f"\n== 9. Break-even landed cost for the 35% margin line at Rs 599, 5% GST, base order costs: Rs {base_ - 0.35*599:.0f} per 20-pack = Rs {(base_ - 0.35*599)/20:.1f} a sachet ==")
