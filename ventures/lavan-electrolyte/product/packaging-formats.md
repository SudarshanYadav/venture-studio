# Packaging formats: buildable options, cost and label constraints
Date: 2026-12-08 | Author: Flavour & Product Developer | "the product" = Lavan (placeholder). Desk only; no supplier contacted, nothing ordered. Price is not set or recommended here.
Tags: **O** = page or regulation text opened; **S** = search snippet or marketplace listing only; **E** = my estimate (reasoning shown); **Q** = a supplier quote (none exist yet). Confidence H/M/L. Script and output: `product/calc/packaging_costs.py`, `product/calc/packaging_costs_output.txt`.
**Read this first:** I found no published India price for short-run printed cartons, stick film or finishes. Every rupee figure below is **E** (built from marketplace listings **S** plus setup-cost logic), confidence **Low**. It is good enough to rank options and size the CAC effect, not to budget. Only quotes (see "Needs founder OK") turn it into numbers.

## 00. UPDATE 2026-12-08 (founder decisions): 30-stick monthly pack, working price Rs 70 per serving
Founder set: format = **30 sticks** (one a day for a month); working price Rs 70 per serving, about Rs 2,100 per 30-stick box incl. taxes (70 x 30 = 2,100). The price is the founder's; I only show packaging as a share of it. Sections 1 to 6 below were written on a 20-stick basis; **this section and `calc/packaging_costs_output.txt` (30-stick block) take priority**. 20, 15 and 10 counts are kept as notes only.
Carton for 30: 81 x 114 x 66 mm, 2 columns of 15 sticks, same front panel (92.3 cm2); blank about 837 vs 621 cm2, so I add 15% to variable carton cost (E). Alternative 3 columns x 10 deep would be about 113 x 114 x 46 mm (wider, less shelf-friendly; not costed). Contents about 168 g, about 198 g with a baseline carton, about 288 g with rigid (script).

| Spec (30 sticks) | Carton Rs at 500 / 1,000 / 2,000 (E) | Sticks film + fill (E) | Packaging total at 1,000, Rs | % of Rs 2,100 at 1,000 (low-high, mid) |
|---|---|---|---|---|
| GOOD: tuck-end, 350 gsm, matte lam | 26-47 / 18-32 / 14-25 | 26-61 | 44-94 | 2.1-4.5%, mid 3.3% |
| Digital-print carton (500 first run) | 24-54 / 22-50 / 21-48 | 26-61 | 48-112 | 2.3-5.3%, mid 3.8% |
| BETTER: textured board, soft-touch, blind-embossed ring | 61-110 / 41-72 / 31-54 | 26-61 | 66-134 | 3.2-6.4%, mid 4.8% |
| Paper tube | 44-104 / 40-92 / 37-86 | 26-61 | 65-154 | 3.1-7.3%, mid 5.2% |
| PREMIUM: rigid drawer + insert | 92-191 / 86-176 / 84-168 | 26-61 | 112-238 | 5.3-11.3%, mid 8.3% |
Outer courier shipper (E Rs 10-25) adds 0.5 to 1.2% of Rs 2,100. Powder, salts, flavour, co-packer margin, GST (rate not checked; ask the professional), shipping and payment fees are **not** in these figures. Range at 500 vs 2,000: BETTER is 4.1-8.2% at 500 and 2.7-5.5% at 2,000.

**What changes with the Rs 2,100 price:**
1. Packaging is 3 to 9% of price, so the CAC penalty I derived for 20 sticks (based on the superseded Rs 599 ratio, section 6) **no longer applies**; the finance analyst must rerun with the new price and real quotes. A rigid box is now affordable on cost alone.
2. The bigger risk is **perceived value**: Rs 70 per serving is about 5 to 6 times the Rs 12 per tablet I computed for Fast&Up (`product-spec.md`, S); the pack must justify it in the hand. That argues for **BETTER as the minimum**, and for taking a rigid sample to the founder's print mock-up to compare in the hand. A taste panel (`taste-panel-protocol.md`) should also test willingness to pay before inventory.
3. A pre-order at Rs 2,100 raises refund and consumer-law stakes (honest ship date, refund on request); not a packaging matter but flagged.
4. A 30-stick box needs a 12-month shelf-life evidence base for the monthly pack; each opened stick is sealed so opened-box humidity is not an issue (an advantage of sticks over tubs).
**Updated recommendation:** build **BETTER** for the first run (digital proof, then offset once label text is frozen); quote PREMIUM rigid alongside as an option; do not decide until quotes and a rigid hand sample exist.

---

## 0. Is this the right job and next step?
Yes, with two conditions.
1. **Right job:** pack format drives unit cost, MOQ and shelf life more than most flavour choices do, and the Brand Strategist cannot choose a finish or shape that the printer cannot build at 500 to 2,000 units. Doing it before more pack art is sound.
2. **Not the critical path:** FSSAI category and the brand-owner licence still gate the first sale (`fssai-route.md`). Packaging decisions should not wait for them, but artwork must not be finalised before the professional check (the carton must carry label items whose wording depends on category).
3. **One thing that matters more than carton finish:** the stick film. The carton is a decoration and shipping layer; the aluminium-foil laminate is what protects hygroscopic powder (see 2). Spend premium money on the carton only after the film and the co-packer's film MOQ are known.
4. The 20 stick / 81x114x46 mm sizes are still the Art Director's assumptions. The co-packer's film width and fill machine decide the real stick size, so **lock the carton dieline only after the co-packer confirms the stick**.

## 1. Carton and outer pack options (unit cost per carton, 20 sticks, Rs, E)
Formula: variable cost + fixed (plates, die, setup) divided by quantity. Inputs are in the script. Add about 8% spoilage to any offset order (500 becomes about 540 sheets; the printer charges for it).

| Option | 500 | 1,000 | 2,000 | Tooling / one-off (E) | Lead time (E) | Robustness in courier | Sustainability | Verdict |
|---|---|---|---|---|---|---|---|---|
| **Tuck-end folding carton**, 350 gsm board, offset print, matte lamination or varnish | 25-45 | 17-30 | 13-22 | Plates + cutting die: Rs 8-15k | 2-3 weeks after proof | Good if placed in a corrugated mailer; edges scuff | Paper, recyclable (lamination hurts recycling) | **Baseline** |
| Same, **dispenser front** (tear-out sticks) | +3-6 | +2-5 | +2-4 | Larger die: add Rs 3-5k | same | Sticks can fall out if the tear-out is large | Same | Skip at launch: weaker barrier to handling, more design risk |
| **Textured or uncoated board**, 2 spot colours, soft-touch lamination, blind emboss of the ring | 58-106 | 38-68 | 28-49 | Emboss die Rs 5-12k; plates Rs 3-6k; die Rs 5-10k | 3-4 weeks | Soft-touch scuffs and shows fingerprints; emboss can crush at the edges in transit | Soft-touch film is plastic | **Premium look at carton level** |
| **Rigid two-piece drawer box**, printed wrap, EVA or board insert | 82-170 | 76-155 | 73-148 | Die and wrap tooling Rs 6-15k | 3-5 weeks | Good protection but adds weight (about 90 g) and shipping size | Heavy, mixed materials | Only if the founder wants a gift-grade pack; cost swallows the CAC budget |
| **Paper tube** (about 60x110 mm, printed wrap, lid) | 40-94 | 35-82 | 32-76 | Rs 5-12k | 2-4 weeks | Tubes can crush if thin; round shape ships awkwardly | Recyclable if no plastic lid | Distinct shelf look; not preferred (sticks do not nest well) |
| **Tin with refill pouch** | Unknown | Unknown | Unknown | Unknown | Unknown | Strong | Reusable | **No India source found.** Tin plus a refill pouch also needs a second pack and a second label (two label sets under FSSAI). Not for a first run |
| **Variety / sampler carton** (9 sticks: 3 per flavour) | 20-48 | 14-32 | 11-24 | Same as baseline | same | Same | Same | Needed as the trial and the "variety pack" the founder asked for; same die family as the baseline |
| **Digital-print carton** (no plates) | 21-48 | 20-44 | 19-42 | Setup Rs 1.5-4k | 1-2 weeks | Same as baseline | Same | **Best for the first 500** and for the printed proof round; cost does not fall with volume, so switch to offset above about 1,000 (E) |

Sources behind the ranges:
- Marketplace listings (**S**): plain 350 gsm carton at Rs 5.50 and Rs 6 per piece, a 350 gsm laminated carton at Rs 27, a glossy-laminated carton at Rs 18, offset-printed mono cartons at Rs 15-25 per piece ([IndiaMART duplex box printing](https://m.indiamart.com/impcat/duplex-box-printing-services.html), [mono cartons](https://m.indiamart.com/impcat/mono-cartons.html), seen 2026-12-08). These are bulk-style prices with no quantity stated, so I set my estimate well above them for 500 to 2,000 units. **Gap:** the listings do not show the cost of setup at small runs.
- Rigid boxes (**S**): drawer rigid box at Rs 180 for a large 10x10x3 inch box, a Rs 55 drawer box, and Rs 150 at MOQ 1,000 for a gift box; one Ahmedabad printer states MOQ 500 and a 15-20 working day lead time ([Step Design Printways](https://m.indiamart.com/stepdesign-printways/magnetic-box.html), [The Paper Box](https://m.indiamart.com/thepaperbox/rigid-box.html), [Synthesis Communications](https://www.indiamart.com/synthesiscommunications/printed-gift-box.html), seen 2026-12-08). My Rs 70-140 for a small printed box with an insert is **E**.
- Paper tubes (**S**): plain tubes Rs 10-16 per piece, laminated printed tubes Rs 25-100 at MOQ 500, MOQ 2,000 to 5,000 on cheaper tubes ([Govinddevji](https://m.indiamart.com/govinddevjipackagingindustries), [Exportersindia](https://www.exportersindia.com/indian-suppliers/kraft-paper-tubes.htm), seen 2026-12-08).
- Digital short runs (**S**): a Greater Noida printer says it targets 100-200 box orders on a Ricoh press ([Indian Printer & Publisher](https://indianprinterpublisher.com/?p=78176)); no price found. A US source says digital avoids plate cost and offset suits 500 and above (not India, indicative only).
- Typical suppliers and cities (**S**, desk only, not vetted): Delhi NCR, Sonipat, Ahmedabad, Pune, Mumbai for cartons and rigid boxes; Jaipur for tubes. The Brand Strategist and founder should shortlist 3 printers with food-carton experience; I did not check food-contact compliance of any printer (see unverified list).
- **Outer shipper:** any option needs a corrugated mailer for courier. Not priced here (no source; **E** Rs 10-25 per order). Courier weight per 20-pack: about 112 g of contents, 142 g with the baseline carton, 232 g with a rigid box (script, **E**).

**How numbers change with volume:** the baseline carton falls about 50% between 500 and 2,000 (Rs 35 mid to Rs 17.5 mid), because setup is spread. Rigid boxes barely fall (Rs 126 to Rs 110 mid) because per-unit handwork dominates. Digital is flat. At 500 units the carton is a larger share of cost than the sticks.

## 2. Stick (sachet) specification
| Item | Recommendation | Basis |
|---|---|---|
| Structure | **PET / aluminium foil / PE** (for example PET 12 um, Al 7 um, PE 30 um, about 70 g per square metre, **E**) | Structure is standard for powder stick packs and protects against moisture, oxygen and light ([Packworld stick-pack material](https://www.packworld.com/leaders-new/materials/plastics-resins/press-release/13282968/stick-pack-material), snippet **S**). The earlier pudding-powder shelf-life study in `product-spec.md` is directional only |
| Why foil matters here | Electrolyte salts and fruit powders are hygroscopic (**I**, Medium). Sticks with metallised PET or paper-only film will cake sooner; confirm with the co-packer's stability data | Not a measured result for our powder |
| Matte vs soft-touch | Matte varnish or matte OPP on the outside is cheap and reads premium; soft-touch lacquer on a stick is possible but adds cost and rubs off in transit (**E**, to confirm with the converter) | Founder-visible feel is decided by a printed sample, not a spec |
| Paper-based laminate | Paper/PE/Al/PE four-ply exists (**S**, [CPHI listing](https://www.cphi-online.com/product/4-ply-laminates-paper-pe-alu-foil-pe/)) and gives a natural-paper feel with a foil barrier, but tear and seal behaviour on a stick line is **Unknown** until the co-packer tests it | Ask as a quote option |
| Tear notch | Both sides, about 3 mm deep, laser-scored or die-notched | Standard; judge by the tear test in `product-spec.md` section 3 |
| Size | 32 x 108 mm flat (Art Director's assumption) gives a web of about 74 mm and 0.56 g film per stick (script) | Final size depends on the fill machine and the film width the co-packer holds |
| Film cost per stick | Rs 0.22-0.51 printed (**E**, assumes Rs 400-900 per kg printed laminate) | No India film price found |
| Fill and seal per stick | Rs 0.6-1.5 (**E**); listings for contract packing show Rs 0.25 and Rs 2 per unit with no definition ([Rockingtea](https://m.indiamart.com/rockingteaprocessor/packaging-services.html), [Instapack](https://m.indiamart.com/instapackenterprise/contract-packaging-services.html), **S**) | Co-packer quote needed |
| Printed film MOQ | **Unknown.** Printed laminate rollstock usually has a minimum run per design (typically larger than a first run, **I**). Cheapest fix: **one generic printed film** (ring mark plus neutral colour) with a flavour sticker or a printed flavour band, instead of three printed designs | The lever noted in `product-spec.md` section 1; ask the co-packer and a converter |
| Min run on co-packer | Unknown. Stick-pack MOQ is per flavour batch, not per film (**I**) | `copacker-shortlist.md` |

Per pack of 20, film plus fill is about Rs 17-41 (**E**, script). That is stick packaging cost only; powder and salts are separate.

## 3. Finish costs (per carton, E; setup in rupees, E)
| Finish | Added per carton | One-off | Notes |
|---|---|---|---|
| Uncoated textured board vs coated | 0 to +2 | none | Feel is cheap and strong; but uncoated board absorbs ink, so solid colours look duller; ask for a printed swatch |
| Matte lamination | +0.5 to +1.5 | none | Baseline; protects from scuffs |
| **Soft-touch lamination** | +1 to +3 | none | Strong premium cue; fingerprints show on dark colours; on a light paper carton the risk is lower |
| Blind emboss (the ring) | +1 to +3 | die Rs 5-12k | Cheap way to make the level-ring logo tactile without ink |
| Hot foil | +2 to +5 | block Rs 3-8k per area | Foil area adds block cost; avoid unless the brand asks |
| Spot UV | +1 to +3 | film and screen Rs 2-5k | Pairs with matte for contrast |
| Digital vs offset | digital Rs 19-48 flat per carton; offset Rs 13-30 at 1,000 for the baseline | offset plates Rs 3-8k | Digital for 500 and for proof rounds; offset beyond about 1,000 |
All of these are **E** with Low confidence: carton blank is about 620 square centimetres (script), common finishing rates per square metre times that area give well under Rs 1 in material, and printers add a setup minimum. No Indian price list was found.

## 4. Count options: 10, 15, 20 or 30 sticks (founder chose 30 on 2026-12-08; table kept as a note)
Carton sizes (2 columns, upright, script): 10 = 81x114x26 mm; 15 = x38; 20 = x46; 30 = x66. Front panel stays 92.3 square centimetres, so the front art does not change.
| Count | Contents weight | Stick film+fill per pack (E) | Carton surface | Notes |
|---|---|---|---|---|
| 10 | 56 g | Rs 8-20 | 286 cm2 | Trial size; fixed carton and shipping cost is a large share |
| 15 | 84 g | Rs 13-31 | 333 cm2 | Half-month; weak habit story |
| 20 | 112 g | Rs 17-41 | 364 cm2 | Brief's current count |
| 30 | 168 g | Rs 26-61 | 442 cm2 | One stick a day for a month |

**Is 30 a better daily mechanic?** Yes on story and economics, with a cash caveat. A 30-count aligns with a daily habit and a monthly reorder, and spreads the fixed carton, shipping and CAC over 50% more sticks. But first-run powder and film cash rises 50% per carton, and with three flavours each batch must still meet the co-packer's per-flavour MOQ. My recommendation: **design the carton family so 30 is a dieline change (depth only), launch the pre-order test with 20, and let the founder test 30 as the second option.** The decision depends on price and the unit-economics model, which are the founder's and the finance analyst's. I do not recommend a price.

## 5. FSSAI and Legal Metrology constraints on the pack
Source opened: FSSAI compendium of the Labelling and Display Regulations 2020, "Version-II (29.12.2021)", text extracted locally ([PDF](https://www.fssai.gov.in/upload/uploadfiles/files/Compendium_Labelling_Display_04_01_2022.pdf), **O**, 2026-12-08). Citations below are regulation numbers from that text. **Verify with a professional before launch.** I opened a compendium, not the gazette; amendments after 2021 may exist (I did not check).

| Item | Rule | Effect on carton and stick |
|---|---|---|
| Outer wrapper must repeat all declarations | Reg 4(8): an outside container or wrapper displayed for retail sale must carry all declarations required on the package, unless transparent and the inner declarations are readable | If sticks are sold only inside the carton, **the carton must carry every declaration**; with a window, at least one stick must show them |
| Exemption for small packs | Reg 8(1): surface area not more than 100 cm2 is exempt from ingredient list, batch or lot number, nutrition information, additive declarations, licence number and logo, importer address, instructions for use, **but these must appear on the multi-unit package**; Reg 8(1)(a): date of manufacture not required below 30 cm2 | A stick of 32x108 mm has a surface of about 69 cm2 (both faces, script): exempt from the list above; date of manufacture is **not** exempt (above 30 cm2). Whether "surface area" means one face or both is not defined in the text I read: **Unknown, ask the professional** |
| Where "area of PDP" is measured | Reg 6(2): PDP not less than 40% of height times width of the largest panel for rectangular packs | Carton front is 92.3 cm2, which is 100% of the largest panel; the exemption in 8(1) speaks of "surface area of the package", which for the carton is about 364 cm2 (script), so **the carton is not exempt** |
| Letter height (FSSAI) | Reg 6(3) Table I as substituted (operative 1 July 2022): PDP up to 200 cm2, 1 mm; 200 to 500 cm2, 2 mm; (500 to 2,500 cm2, 3 mm) | Carton front at 92 cm2: 1 mm minimum for FSSAI-required text. **Net quantity, retail price, expiry or best-before and consumer-care details follow Legal Metrology**, not this table (proviso to Reg 6(3)) |
| Mandatory declarations in Schedule II | Reg 7(1): not less than 3 mm; proviso: where the package surface is up to 30 cm2 and holds a sweetener, 1 mm | Applies if a table sweetener is declared; relevant to a stick or carton with a sweetener statement |
| Veg mark | Reg 5(4) and size table: circle diameter 3 mm for PDP up to 100 cm2, 4 mm for above 100 to 500 cm2 | Our front is 92.3 cm2 so 3 mm; if the front grows past 100 cm2 the circle grows to 4 mm |
| FSSAI logo and licence | Reg 5(7)(b): the brand owner's logo and licence number; in addition the manufacturer's licence number if different | **Two licence numbers may appear** (brand owner and co-packer); route question stays in `fssai-route.md` |
| Name and address | Reg 5(6)(a): brand owner's name and complete address with the qualifying word (Marketed by, and so on) | Back panel space |
| Barcode relief | Reg 8(5): the brand owner's address and the other party's licence number may be given in a barcode or GTIN | Optional, ask the professional |
| Other particulars | Reg 5(1) name of food; 5(2) ingredients; 5(3) nutrition information (sodium in mg required, and serving size in g plus servings per pack); 5(5) additive class and INS or name, and flavour declaration; 5(9) batch; 5(10) dates; 5(13) instructions for use (reconstitution); 5(14) allergen declaration | The nutrition panel and ingredient list need a legible area on the back panel; plan **at least a 60x80 mm back-panel block** (E, from typical 1 mm text; not a rule) |
| Date marking | Reg 5(10): date of manufacture or packaging and expiry or use-by; "best before" optional | Print area and date-coding position on both stick and carton |
| Assorted packs | Reg 8(6): the shelf life shown on an assorted pack is that of the item with the earliest shelf life | **Variety carton shows the shortest shelf life among its flavours** |
| Fancy names | Reg 5 (Name of food) and the "brand or fancy name" disclaimer in `fssai-route.md` (1.5 mm for packs under 100 cm2) | Avoid "pure", "natural", "fresh" in flavour names |

**If a stick is sold individually** (for example a single-stick sample sold for money; giving it free is a separate question for the professional): the stick must carry what Reg 8(1) does not exempt (name of food, net quantity, price including taxes, date marking, the veg mark, plus Legal Metrology items) and, in practice, the ingredients, nutrition and licence number as well because it is no longer inside a multi-unit package (**I**, not in the text read). **Recommendation:** treat each stick as inside a carton (print flavour name, batch, best-before, veg mark, brand owner's licence number and net weight on every stick anyway; it is cheap and removes the individual-sale risk).

**Legal Metrology (net quantity, price, letter height):** I did not open the official Rules. Secondary sources conflict: one gives an area-based height table (under 100 cm2: 1 mm), another says the rule was amended to a single height for all declarations ([Khaitan consolidated Rules](https://www.khaitanco.com/sites/default/files/2026-03/Legal%20Metrology%20%28Packaged%20Commodities%29%20Rules%202011.pdf) found, not read). **Unknown**; list for the professional. Also needed on the carton: price inclusive of all taxes, net quantity in grams, month and year of packing, consumer care details (**I**, general knowledge, Low).

## 6. Recommended buildable specs (E; per 20-stick pack)
| | **GOOD** | **BETTER** | **PREMIUM** |
|---|---|---|---|
| Carton | Tuck-end, 350 gsm FBB, offset, matte lamination | Textured uncoated or 350 gsm with soft-touch, 2 spot colours, blind-embossed ring | Rigid two-piece drawer, printed wrap, board insert |
| Stick | Generic printed PET/Al/PE, matte, flavour sticker or band | Same, flavour band printed on film (if converter MOQ allows) | Same as BETTER, soft-touch outer if converter confirms rub resistance |
| Carton cost per unit at 500 / 1,000 / 2,000 | 25-45 / 17-30 / 13-22 | 58-106 / 38-68 / 28-49 | 82-170 / 76-155 / 73-148 |
| Stick film + fill per pack | 17-41 | 17-41 | 17-41 |
| Packaging subtotal at 1,000 (mid, carton + sticks, Rs) | about 53 | about 82 | about 145 |
| Added vs GOOD at 1,000 (mid) | 0 | +30 | +92 |
| Effect on max CAC | none | about Rs 48 lower | about Rs 149 lower |
| Preferred print | Digital for first 500; offset above 1,000 | Offset, with a printed proof first | Wrap offset, box tooling |

**CAC math (SUPERSEDED by section 00: based on the old Rs 599 per 20 working price; kept for method only):** `BRIEF.md` shows profit per order about Rs 269 and max CAC about Rs 437 at the superseded Rs 599 working price; the ratio is 1.62 (script). Each extra Rs 10 of unit cost takes Rs 10 off profit per order and about Rs 16 off the allowed CAC under that ratio. BETTER therefore costs about Rs 48 of CAC headroom per order against GOOD. Those figures use the superseded price and the finance analyst's model, so the finance analyst should rerun them with real quotes. They are not a price recommendation.

**My recommendation:** **BETTER**, built in two steps. Step one: a digital-print GOOD carton (about 500 units, no plates) in textured-feel board for the founder's printed mock-up and the first real-pack photography; step two: offset BETTER only once flavours and label text are frozen (after the FSSAI professional check) and quotes confirm the number. Reason: the founder wants premium and daily-brand feel; soft-touch and a blind-embossed ring deliver the touch cues cheaply (about Rs 30 per pack more than baseline, E); rigid box takes about a third of the CAC headroom (149 of 437) and adds weight. The Brand Strategist's teardown (`brand/packaging/teardown.md`) may argue otherwise; I did not duplicate it.

## 7. Verification
- Every cost: sourced as listing (**S**) or labelled **E** with reasoning; no supplier quote exists.
- Arithmetic: `calc/packaging_costs.py`, output saved. Checked by recomputation: web 74 x 108 mm = 79.9 cm2 (0.56 g film, 70 g/m2); unit costs equal variable + fixed/qty; ratio 437/269 = 1.62; carton surface for 20 sticks is 364 cm2 (above 100); front 92.3 cm2.
- Five spot checks against the opened FSSAI text: Reg 4(8) outer wrapper; Reg 8(1) 100 cm2 exemption and "multi-unit packages"; Reg 6(3) Table I substitution (1 mm up to 200 cm2); veg mark 3 mm up to 100 cm2 and 4 mm above 100 to 500 cm2; Reg 8(6) assorted packs earliest shelf life. All match the extracted text.
- CLAUDE.md section 7 check: no health or performance wording, no "ORS", no "natural", "clean" or "sugar-free" used as a claim; no price recommended.

## 8. Could not open or verify
Printed carton or stick-film prices from any converter; Legal Metrology Rules text (conflicting secondary sources); FSSAI post-2021 amendments; whether "surface area" in Reg 8(1) is one face or both; whether a brand owner needs its own licence number on the pack; food-contact compliance of any printer, inks or laminate (FSSAI packaging regulations not opened); stick-pack MOQ and film width of any co-packer; tin-and-pouch costs; real courier damage rates.
**Verify with a professional before launch:** all section 5 items, especially the 100 cm2 exemption reading, individual-stick sale, assorted-pack shelf life, brand-owner licence display.

## 9. Needs founder OK (ready, not taken)
1. Quote requests to 2 to 3 carton printers (digital and offset), 1 to 2 stick-film converters, and the co-packers already shortlisted, using the specs in section 6; template can be drafted. (Contact: CLAUDE.md section 8.)
2. Printed mock-up: digital-print 20 cartons (E Rs 1,000-2,500 in total, no source) plus 3 stick samples, as already proposed for the step 4 print mock-up.
3. Food-law professional fee (Unknown) to settle the 5 items in section 5.
