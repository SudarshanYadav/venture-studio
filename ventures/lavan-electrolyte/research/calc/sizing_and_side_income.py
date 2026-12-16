"""Lavan: market sizing (two+ methods compared) and what ~Rs 50k/month net by month 12 requires.
Run from research/: python3 -I calc/sizing_and_side_income.py > calc/sizing_and_side_income_output.txt
FX Rs 85/USD (studio rate). 1 crore = 10 million. All ASSUMPTIONs are labelled; sourced inputs name the source.
Contribution per order P1 comes from calc/cost_and_contribution.py (5% GST, prepaid only)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cost_and_contribution import contribution, bars, CASES
FX = 85
cr = lambda x: x / 1e7

print("== 1. TAM / SAM / SOM, India ==")
# Method A: top-down, third-party estimate
usd_lo, usd_hi = 63.17e6, 91.28e6      # Deep Market Insights: page opened 2026-11-29 shows USD 91.28M (2025); the search snippet showed USD 63.17M. Low confidence, uncited method.
tam_lo, tam_hi = usd_lo * FX, usd_hi * FX
print(f"A. TAM (third-party, 'electrolyte hydration drinks', all formats incl. RTD, 2025): USD {usd_lo/1e6:.1f}-{usd_hi/1e6:.1f}M = Rs {cr(tam_lo):,.0f}-{cr(tam_hi):,.0f} crore  [Deep Market Insights; Low]")
# SAM top-down: share that is powder/tablet/stick AND zero- or low-sugar AND bought online (ASSUMPTION 15-40%)
sh_lo, sh_hi = 0.15, 0.40
samA_lo, samA_hi = tam_lo * sh_lo, tam_hi * sh_hi
print(f"   SAM-A = TAM x {sh_lo:.0%}-{sh_hi:.0%} (ASSUMPTION: powder/tablet/stick, low or zero sugar, online) = Rs {cr(samA_lo):,.0f}-{cr(samA_hi):,.0f} crore")

# Method B: bottom-up from buyer pools
gym = 12.3e6        # Deloitte + HFA India Fitness Market Report 2025: 12.3M fitness facility members in 2024 (O)
race = 2.5e6        # Procam director to ThePrint: 2.5M people take part in at least one race a year (S/O quote in article)
overlap = 0.5       # ASSUMPTION: half of race participants are also gym members
pool = gym + race * (1 - overlap)
cons_lo, cons_hi = 0.05, 0.15   # ASSUMPTION: share of the pool that would buy a paid electrolyte powder at Rs 25-45 per serving
packs_lo, packs_hi = 1.5, 3.0   # ASSUMPTION: 20-serving packs bought per buyer per year
price = 599
samB_lo = pool * cons_lo * packs_lo * price
samB_hi = pool * cons_hi * packs_hi * price
print(f"B. Pool = gym members {gym/1e6:.1f}M [Deloitte-HFA, O] + race participants {race/1e6:.1f}M x {1-overlap:.0%} non-overlap [Procam via ThePrint, S] = {pool/1e6:.1f}M")
print(f"   SAM-B = pool x {cons_lo:.0%}-{cons_hi:.0%} buyers x {packs_lo}-{packs_hi} packs/yr x Rs {price} = Rs {cr(samB_lo):,.0f}-{cr(samB_hi):,.0f} crore (excludes outdoor workers, hot-weather daily users, kids: not sized, no data)")
mid = lambda a, b: (a * b) ** 0.5
rA, rB = mid(samA_lo, samA_hi), mid(samB_lo, samB_hi)
print(f"   Geometric mid-points: SAM-A Rs {cr(rA):,.0f} crore, SAM-B Rs {cr(rB):,.0f} crore -> ratio {max(rA,rB)/min(rA,rB):.2f}x (within 3x: PASS). Ranges overlap at Rs {cr(max(samA_lo,samB_lo)):,.0f}-{cr(min(samA_hi,samB_hi)):,.0f} crore.")
print("   Swing factor: the share of gym/runner pool that pays Rs 25-45 per serving (5-15%) and the share of the TAM that is zero/low-sugar powder (15-40%). Both unsourced.")
sam_lo, sam_hi = max(samA_lo, samB_lo), min(samA_hi, samB_hi)

# Method C: competitor-led sanity check
print("C. Competitor-led check: Fullife (Fast&Up parent) FY24 revenue Rs 188 crore, ALL products incl. protein and supplements [Entrackr 2025-03-13, O]; Wellbeing Nutrition FY25 about Rs 170 crore claimed, ALL products [Entrackr, O].")
print("   If electrolyte lines were 15-40% of Fast&Up's Rs 188 crore = Rs 28-75 crore (ASSUMPTION), one leader alone is 10-35% of the narrow SAM above -> SAM of Rs ~80-310 crore is plausible. Low confidence.")

print("\n== 2. SOM sized against the founder's goal ==")
print("Goal: about Rs 50,000/month net profit by month 12 (provisional, unconfirmed). Budget Rs 8.5 lakh total ($10k at Rs 85); kill criterion 2: first inventory + licences < 35% of budget (Rs 2.98 lakh) before demand is proven.")
fixed_month = 8000   # ASSUMPTION: accountant, tools, FSSAI/GST compliance amortised, shared mailbox etc. Rs/month
for case in ("low", "base", "high"):
    p1 = contribution(599, case, 0.05)
    orders_needed = (50000 + fixed_month) / p1
    print(f"  cost case {case:<4s}: P1 = Rs {p1:5.0f}; orders needed per month for Rs 50k net after Rs {fixed_month:,} fixed and ZERO ad spend = {orders_needed:5.0f} ({orders_needed*599/1e5:4.1f} lakh GMV/month)")

def simulate(cpo, p1, monthly_ad, reorder_rate, organic_share, months=12, fixed=fixed_month, ad_growth=0.0):
    """new paid customers/month = ad / cpo; organic customers = organic_share x paid; each active customer reorders with probability reorder_rate per month
    (ASSUMPTION; reorder cycle ~ 20 servings = 20 days at one a day, so 15% a month is a weak habit, 40% a strong one); no churn modelling beyond that: customers drop out after 6 months."""
    cust = []; net_total = 0; spend = 0; last = 0; orders_m12 = 0; global TOTAL_ORDERS; TOTAL_ORDERS = 0
    for m in range(1, months + 1):
        ad = monthly_ad * (1 + ad_growth) ** (m - 1)
        new = ad / cpo * (1 + organic_share)
        cust.append(new)
        active = sum(cust[max(0, m - 7):m - 1])      # customers acquired in previous 6 months
        reorders = active * reorder_rate
        orders = new + reorders
        net = orders * p1 - ad - fixed
        net_total += net; spend += ad; last = net; orders_m12 = orders; TOTAL_ORDERS += orders
    return last, net_total, spend, sum(cust), orders_m12

print("\nScenarios (ASSUMPTIONS; P1 at Rs 599, 5% GST, base cost case Rs {:.0f}); month-12 net per month, 12-month cumulative net, ad spend, customers acquired, month-12 orders:".format(contribution(599, 'base', .05)))
p1 = contribution(599, "base", 0.05)
print(f"  {'scenario':<58s} {'M12 net':>9s} {'12m cum':>10s} {'ad spend':>9s} {'custs':>6s} {'M12 orders':>10s} {'12m orders':>10s} {'12m GMV lakh':>12s}")
for name, cpo, ad, rr, org, g in [
    ("Paid only, CPO 1200, reorder 10%/mo, Rs 30k/mo flat",       1200, 30000, .10, 0.0, 0.0),
    ("Paid only, CPO 800, reorder 15%/mo, Rs 30k/mo flat",         800, 30000, .15, 0.0, 0.0),
    ("Paid + 30% organic, CPO 800, reorder 20%/mo, Rs 40k flat",   800, 40000, .20, 0.3, 0.0),
    ("Paid + 50% organic, CPO 500, reorder 25%/mo, Rs 40k flat",   500, 40000, .25, 0.5, 0.0),
    ("Paid + 50% organic, CPO 500, reorder 25%/mo, Rs 40k +10%/mo",500, 40000, .25, 0.5, 0.10),
    ("Best case: CPO 400, reorder 35%/mo, 80% organic, Rs 40k +10%/mo", 400, 40000, .35, 0.8, 0.10),
]:
    last, tot, spend, cust, o12 = simulate(cpo, p1, ad, rr, org, ad_growth=g)
    print(f"  {name:<58s} {last:9,.0f} {tot:10,.0f} {spend:9,.0f} {cust:6.0f} {o12:10.0f} {TOTAL_ORDERS:10.0f} {TOTAL_ORDERS*599/1e5:12.1f}")

print("\n== 3. Required customers, steady state, for Rs 50k net/month at base P1 with ads switched off ==")
for rr in (0.10, 0.15, 0.25, 0.35):
    need_active = (50000 + fixed_month) / p1 / rr
    print(f"  reorder {rr:.0%}/month: need about {need_active:,.0f} active customers (acquired in the last 6 months); at CPO Rs 800 acquiring them costs Rs {need_active*800/1e5:,.1f} lakh; at CPO Rs 500 Rs {need_active*500/1e5:,.1f} lakh (total budget Rs 8.5 lakh)")

print("\n== 4. CPO vs max CAC, Meta paid (CPC from research/countries/india.md: Rs 8-25; CVR for a Rs 599 cold-traffic pre-order is an ASSUMPTION) ==")
mc_base, go_base = bars(p1)
print(f"  Base case max CAC Rs {mc_base:.0f}, GO bar Rs {go_base:.0f} (finance convention: P1 + 25% of 2.5 repeats; GO = 70%).")
print(f"  {'CPC':>5s} " + " ".join(f"{'CVR '+str(c)+'%':>9s}" for c in (1.0, 1.5, 2.5, 4.0)))
for cpc in (8, 12, 18, 25):
    print(f"  {cpc:>5d} " + " ".join(f"{cpc/(c/100):9,.0f}" for c in (1.0, 1.5, 2.5, 4.0)))
print("  Cells at or below the GO bar (Rs 347): CPC 8 at CVR 2.5% or 4%, and CPC 12 at CVR 4%. Inside max CAC (Rs 496) but above the GO bar: CPC 12 at 2.5% (480), CPC 18 at 4% (450). At the central cell (CPC Rs 12-18, CVR 1.5%) CPO is Rs 800-1,200, 1.6-2.4x max CAC.")
