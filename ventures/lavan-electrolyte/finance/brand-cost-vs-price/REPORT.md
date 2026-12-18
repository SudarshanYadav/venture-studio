# Cost to make vs selling price per serving: India electrolyte brands and Lavan options
Date 2026-12-09 | Finance Analyst | Desk only, no contact, no spend. Founder ask: cost vs selling price across the brands in the formulation comparison.
**Every competitor cost and margin here is OUR ESTIMATE, not a fact about any brand.** Lavan rows use the founder's working price Rs 70 per serving (Rs 2,100 per 30 incl. tax); we do not propose a price. Confidence: **Low** throughout (no quote, no brand cost data).
Files: `calc/model.py` (inputs in one block; run `python3 -I calc/model.py`), `calc/model_output.txt`, `cost-vs-price.csv`, `cost-vs-price.html`, `screenshots/`.

## Method (formulas)
- Cost per serving = ingredients + conversion (film + fill/seal, or tablet compression) + co-packer margin and QA/wastage 15-30% x (ingredients + conversion) + secondary pack share. Excludes shipping, payment fees, returns, marketing, channel take, and one-off development, testing and licence fees.
- Ingredients: **formula-based (F)** where mg are published (Lavan A-lite and B from the brief; HydraSalt, Supply6, Humantra panel), **cluster-based (C)** otherwise: cluster Rs/kg x serving g + adders. Zero-sugar vitamin cluster blend Rs 203-499/kg is derived from A-lite per gram incl. flavour; sugar, ORS-glucose, effervescent and tub clusters (Rs 100-260, 90-200, 300-600, 250-600/kg) are our guesses (E).
- Net price = lowest listed price incl. tax / (1 + 18%). Gross margin (GM) = 1 - cost / net price, at the lowest listed price; the CSV also has GM at the MRP-based price and after an assumed 15-30% channel take (I).
- Lavan scale: carton = variable x 1.15 + fixed / boxes (packaging script); printed film setup Rs 10-30k one-off (E, new here; the packaging file lists film MOQ as Unknown); film and fill per stick drop at 5,000 boxes (E).

## Headline table (Rs per serving; GM = gross margin)
| Product | Lowest price incl. tax | Net ex-tax | Est. cost | Est. GM (lo-hi, mid) | Price/cost (mid) | Conf. |
|---|---|---|---|---|---|---|
| **Lavan A-lite, BETTER carton, 1,000 boxes** | 70.00 | 59.32 | 3.6-8.9 | 85-94% (89%) | 9.5x | Low |
| **Lavan A-lite, BETTER, 5,000 boxes** | 70.00 | 59.32 | 2.6-6.3 | 89-96% (92%) | 13.4x | Low |
| **Lavan B, BETTER, 1,000 boxes** | 70.00 | 59.32 | 3.5-8.7 | 85-94% (90%) | 9.7x | Low |
| **Lavan B, BETTER, 5,000 boxes** | 70.00 | 59.32 | 2.5-6.2 | 90-96% (93%) | 13.7x | Low |
| Lavan A-lite, GOOD carton, 1,000 | 70.00 | 59.32 | 2.9-7.6 | 87-95% (91%) | 11.4x | Low |
| Lavan A-lite, PREMIUM rigid, 1,000 | 70.00 | 59.32 | 4.8-11.6 | 80-92% (86%) | 7.2x | Low |
| Humantra (ref., UK/UAE, VAT 5%, Indian input prices as proxy) | 106.00 | 100.95 | 2.8-8.9 | 91-97% (94%) | 17.3x | Very low |
| Liquid I.V. (HUL) 16 g stick | 95.00 | 80.51 | 3.6-10.7 | 87-96% (91%) | 11.3x | Low |
| Briyo Daylift 8 g | 48.70 | 41.27 | 3.7-10.1 | 76-91% (83%) | 6.0x | Low |
| AQUON sachet | 45.00 | 38.14 | 2.3-6.6 | 83-94% (88%) | 8.5x | Low |
| Wellbeing HydraSalt 6 g | 42.60 | 36.10 | 3.3-9.0 | 75-91% (83%) | 5.8x | Low |
| Kenvue ORSL 200 ml RTD | 39.48 | 33.46 | 8.0-18.8 | 44-76% (60%) | 2.5x | Very low |
| Curiously +IVE 4 g | 37.45 | 31.74 | 1.8-5.3 | 83-94% (89%) | 8.9x | Low |
| Sharrets 5 g scoop | 37.40 | 31.70 | 2.7-6.6 | 79-92% (85%) | 6.9x | Low |
| Fast&Up Salts+ sachet | 30.60 | 25.93 | 1.8-5.3 | 80-93% (86%) | 7.3x | Low |
| What's Up Wellness | 26.60 | 22.54 | 2.3-6.6 | 71-90% (80%) | 5.1x | Low |
| Wishnew HydraFuel 10 g | 24.00 | 20.34 | 2.0-6.0 | 71-90% (80%) | 5.1x | Low |
| Supply6 Salts 4 g | 23.72 | 20.10 | 2.0-5.9 | 71-90% (80%) | 5.1x | Low |
| Plix coconut premix 10 g | 22.25 | 18.86 | 2.4-7.0 | 63-87% (75%) | 4.0x | Low |
| FDC Electral 21.8 g (medicinal; comparator) | 20.42 | 17.30 | 2.9-7.6 | 56-83% (70%) | 3.3x | Low |
| Glatt Fabnergy 15 g | 20.00 | 16.95 | 2.2-5.9 | 65-87% (76%) | 4.2x | Low |
| Electrokind 21.5 g (medicinal; comparator) | 17.30 | 14.66 | 2.9-7.5 | 48-80% (64%) | 2.8x | Low |
| Sweetmate 5 g | 16.30 | 13.81 | 2.0-5.9 | 57-85% (71%) | 3.5x | Low |
| Fast&Up Reload tablet | 13.25 | 11.23 | 2.5-5.8 | 48-78% (63%) | 2.7x | Low |
| Enerzal 15 g (price is third-party computed) | 6.00 | 5.08 | 2.1-6.5 | -28 to 58% (15%) | 1.2x | Low |

## Key findings
1. **Lavan's cost to make is not the constraint.** At Rs 70, A-lite is about Rs 3.6-8.9 per serving at 1,000 boxes (Rs 109-267 per box), 85-94% GM at the working price; COGS would have to rise 2.8x our mid (2.0x our high, to about Rs 534 per box) before GM falls to 70%. The risks sit elsewhere: willingness to pay at about 1.6-2x the research band, CAC, and quote reality.
2. **A-lite vs B is a cost tie.** Ingredient difference is Rs 0.07-0.13 per serving; total GM differs by under 1 point. Choose on route (Health Supplement legends and sweetener ceiling), taste and label, not cost.
3. **Scale matters more than ingredients.** Cost per box falls from Rs 140-344 at 500 to Rs 109-267 at 1,000, 93-228 at 2,000 and 77-190 at 5,000 (A-lite, BETTER). The drivers are printed-film setup, carton plates/emboss die and fill rate, not powder. Rigid PREMIUM adds about Rs 60 per box (mid) vs BETTER at 1,000 (about 3% of price): affordable on cost alone, as the packaging file says.
4. **Our estimate of the category: most zero-sugar daily products land at 70-90% GM (median about 80% across the 18 India rows), with tablets, ORS-style and sugar-based low-price products at 15-70%.** Price-to-cost ranges from 1.2x (Enerzal) to 11x (Liquid I.V.); Lavan at Rs 70 would sit at 9.5-13.7x, higher than every India product except Liquid I.V. (similar), reflecting its price, not a cheaper cost. Treat the competitor figures as direction only.
5. **Margin is not the pricing argument.** At Rs 40-100 per serving Lavan GM stays 74-96% (see sensitivity); each price point changes gross profit per box (Rs 829 at Rs 40, Rs 1,592 at Rs 70, Rs 2,355 at Rs 100, mid cost) far more than it changes margin %. Whether buyers pay is the open question; that is the founder's call and a test, not a model output.

## Sensitivities (A-lite, BETTER, 1,000 boxes; scenario only, NOT a recommendation)
| Price per serving incl. tax (per 30) | Net | GM (cost hi to lo) | Gross profit per box, mid |
|---|---|---|---|
| Rs 40 (Rs 1,200) | 33.90 | 74-89% | Rs 829 |
| Rs 50 (Rs 1,500) | 42.37 | 79-92% | Rs 1,083 |
| Rs 60 (Rs 1,800) | 50.85 | 83-93% | Rs 1,338 |
| **Rs 70 (Rs 2,100)** | 59.32 | 85-94% | Rs 1,592 |
| Rs 80 (Rs 2,400) | 67.80 | 87-95% | Rs 1,846 |
| Rs 100 (Rs 3,000) | 84.75 | 90-96% | Rs 2,355 |
GST at Rs 70, mid cost: 18% 89.4% GM, 12% 90.0%, 5% 90.6%, 0% 91.1% (rate barely moves margin %; it moves net revenue Rs 59 vs 70).

## Assumptions (all E unless tagged) and what is observed
- **Observed (O/S):** prices per serving and mg where printed (comparison.csv); IndiaMART/TradeIndia listing snippets for raw materials (S, undated, seen 2026-12-09).
- **GST 18%** for HSN 2106 (21069050 compound beverage preparations): third-party sites only (Tally, Gimbooks, Credlix); they list 5/12/18% by subheading, so **not confirmed**. Pharmacy ORS-style products may be taxed differently; not checked. Ask the food-law professional/CA.
- **Co-packer margin 15-30%**, conversion Rs 0.5-1.6 per stick/sachet, secondary pack Rs 0.3-1.2 for competitors, channel take 15-30%: estimates, no source.
- **Unknown serving g** (Fast&Up Salts+ 4 g, What's Up 5 g, AQUON 5 g) assumed; their mg are not published. Competitors' own plants, scale discounts and imports are not modelled (big brands likely pay less, so their true margin is probably higher than shown for ingredients but higher still on other costs: we cannot tell).
- Humantra: not India-sold; priced at Indian raw-material prices as a proxy; B12 premix concentration is the brief's 0.1% so that line is likely overstated. Reference only.
- Kenvue RTD: lump-sum guess; liquid cost structure is not comparable.

## Verification
- `python3 -I calc/model.py` prints every number above; CSV and HTML are generated from the same script run. Lavan ingredient subtotals reproduce the brief's calc 6 (A 0.64-1.33, B 0.57-1.20 excl. flavour; with a Rs 0.15-0.60 flavour/colour line 0.79-1.93 and 0.72-1.80). Carton figures reproduce `packaging_costs_output.txt` at 1,000 (BETTER 41-72 per box; film+fill 26-61 per 30 sticks in the original, mine are 0.85-2.05 per stick plus film setup).
- **Raw-material spot-check (5, plus 2) 2026-12-09, S-tagged snippets:** NaCl food grade Rs 18-40/kg (brief 15-40, in range); potassium citrate Rs 130/kg ([Shri Ram Biochem via IndiaMART](https://m.indiamart.com/shriram-biochem/profile.html); brief 300-600, so our K cost is high-side); erythritol Rs 200-450/kg ([IndiaMART](https://m.indiamart.com/impcat/erythritol.html); brief 200-400, in range); magnesium citrate Rs 230-380/kg ([TradeIndia](https://www.tradeindia.com/products/magnesium-citrate-9614764.html), MOQ 150 kg; brief 400-900, high-side); vitamin C Rs 200-300/kg ([IndiaMART](https://m.indiamart.com/impcat/ascorbate.html); brief 450-800, high-side); coconut water powder Rs 320/kg ([TradeIndia](https://www.tradeindia.com/products/instant-coconut-water-powder-mix-c10286234.html); I used 250-500, in range); stevia Rs 2,000-7,200/kg from the brief (not rechecked). Net: our ingredient ranges are not understated against these listings; listing prices are bulk, undated and food-grade status unverified.
- Playwright screenshots at 1366 and 390 wide (`screenshots/`): page scrollWidth equals viewport at both, no horizontal page overflow (chart and table scroll inside their own containers at 390).
- Guardrails checked: no health claims, no reserved oral-rehydration term used for our product (only quoted as category/brand wording for comparators), no price proposed.

## Needs founder OK
None. No contact, spend or push. Real numbers need co-packer and film/carton quotes (founder OK pending since 2026-12-03).

## What I'd do differently / what we're missing (ranked by impact)
1. **We have a cost model but no demand evidence at Rs 70.** Gross margin of about 90% makes the price look safe; it is not. Cost is 5-10% of price, so the whole plan rests on WTP and CAC. A Rs 2,100 first order from cold Meta traffic is a hard ask; the smoke test should test price points (founder's call) before inventory, and we should model CAC and repeat on the new price (the Rs 289 max CAC in REPORT.md is for the old Rs 599 placeholder and is superseded; I can rerun the unit economics, including shipping, payment fees, returns and repeat, when asked).
2. **Our cost stack is too lean to trust.** Missing: co-packer MOQ per flavour (3 flavours at 1,000 boxes is about 333 boxes or 10,000 sticks per flavour, likely below MOQ), development and stability fees, FSSAI central licence Rs 7,500 a year, label/lab testing, shelf-life write-offs, shipping, payment fees, RTO, free samples. These are mostly fixed or per-order, so they hit cash and first-order profit, not per-serving COGS. Only quotes close this.
3. **Cash, not margin, is the binding constraint**: a 1,000-box run at our mid is about Rs 1.9 lakh of COGS plus one-offs (film Rs 10-30k, carton tooling Rs 20-38k, dev/test unknown) against Rs 8.5L total. Inventory risk should be sized before the first quote request.
4. **GST rate is unconfirmed**; 18% vs 5% moves net revenue by Rs 7 per serving and also the pre-order and MRP wording. Needs the professional.
5. **Competitor margins are decoration**: a Rs 40 lowest price or a 1.2x multiple tells us about price tiers, not about their profit. Do not use them to argue price; use them only to show cost is a minor part of the price in this category.
