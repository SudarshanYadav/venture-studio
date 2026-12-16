# Lavan: sources (ledger)
Updated 2026-11-29 (deep dive, one pass). Status: **O** = opened and read (the part relevant); **S** = search snippet only; **B** = could not open (reason). All accessed 2026-11-29 through curl via the session proxy (WebFetch could not resolve most hosts). Raw captures: `research/raw/<topic>/2026-11-29/` (reviewer names never stored). Scripts: `research/calc/`.

## Tooling note and what could not be read
- **Readable:** Flipkart search, listing and review pages (parsed from `window.__INITIAL_STATE__`; `calc/fk_capture.py`), brand Shopify `/products.json` feeds, brand product pages (200 on first read; after about 40 requests the same hosts returned a bot challenge, HTTP 403), 1mg product pages, IndiaMART directory pages (429 after a few product pages), Google autosuggest, regulator and court PDFs, news pages that did not paywall.
- **Blocked or unreadable (B):** Meta Ad Library (403), Instagram (429), YouTube (not tried beyond search), Reddit (403), Quora, Amazon.in (bot check), Nykaa (403), HealthKart (403), BigBasket (403), Blinkit / Zepto / Instamart product pages (202 / 403), foodnavigator.com (host not allowed), exchange4media (403), Google Trends (429), RBI heatwave table (page did not render the table).
- **So:** no Meta ad observations, no Instagram counts, no Reddit voice, no quick-commerce shelf prices were read. Any statement on those in REPORT is tagged I (inferred) or S.

## Competitors: listings and brand pages
| Source | What it gave | Status |
|---|---|---|
| Flipkart search pages, 16 queries (electrolyte powder, hydration drink mix, fast and up reload, enerzal, electral, glucon-d, gatorade powder, ors powder, sugar free electrolyte powder, liquid iv, unived electrolyte, the whole truth electrolyte, hydrate electrolyte sachets no sugar, nuun, tang glucose, electrolyte tablets) | 420 unique listings parsed, 223 electrolyte-type, 73 brands, 30 brands with 0 ratings; prices, MRP, rating counts. `raw/flipkart/2026-11-29/search-listings-parsed.json` | O |
| Flipkart product pages (20 listings): spec tables, rating histograms | Ingredients, nutrient content, net quantity, packer name and address (co-packer evidence), rating counts. `raw/flipkart/2026-11-29/product-*.json` | O |
| https://in.fastandup.com/products.json (236 products) and https://in.fastandup.com/products/reload-instant-hydration-kiwi-berry | Reload line, prices, sweetener INS 955, "Rs 29.93 per Serving", multipack discounts, FSSAI licence number and manufacturer (Fullife) on page | O |
| https://wellversed.in/products.json | OSMO 30 sachets Rs 389 (MRP 599), jar bundles, Wellcore electrolytes | O |
| https://www.wellbeingnutrition.com/products.json and /products/hydrasalt-electrolyte-drink | Hydrasalt Rs 639 per 15 (MRP 799), sodium 304 mg, K 200, Mg 250, stevia, "Clean Ingredients", free squeeze-bottle gifts, Meta pixel markers in page source | O |
| https://upandrun.in/products.json and /products/mangosteen-salt | Rs 599 / 15, "1000mg sodium per sachet", stevia, third-party lab testing, nav items Bundles, Sweat Test, Subscriptions | O |
| https://unived.com/products.json and /products/daily-hydration | Rs 600 / 20 sachets, "Rs 30 per serving", dextrose 22.02 g per sachet, 2 of 3 flavours unavailable on 2026-11-29 | O |
| https://www.1mg.com/otc/electral-powder-ors-for-replenishing-body-fluids-electrolytes-flavour-orange-otc422026 | Electral 4.4 g Rs 4.68, 21.8 g Rs 22.2, 4.6 stars, 1000+ ratings, NPPA regulated | O |
| https://www.1mg.com/otc/wellbeing-nutrition-hydrasalt-advanced-hydration-electrolytes-sachet-6gm-each-cucumber-lemonade-zero-added-sugar-otc1123376 | Hydrasalt Rs 639 on 1mg (pharmacy channel) | O |
| Zepto, Instamart, Blinkit Electral and Walyte pages (found in a search) | Electral composition per 21.8 g (NaCl 2.6, KCl 1.5, Na citrate 2.9, dextrose 13.5 g); listed on three quick-commerce apps | S (pages returned 202 / 403) |
| BigBasket Gatorade Sports Powder Mix 5 x 25 g Rs 199, 4.1 stars, 118 ratings | Gatorade price | S |
| https://www.liquid-iv.com/products.json and https://www.nuun.in/products.json | US-dollar storefronts (Liquid I.V. 14-stick Rs-equivalent about 1,856 at Rs 85/USD; Nuun USD 7.49 tube); no INR price or India stock observed | O (feed); India availability Unknown |
| Search snippets: Fast&Up sponsorships (Procam running events 2019, Delhi Half Marathon 2020, MPL Scindia Cup 2026, brand athlete Avinash Sable) | Channel evidence | S |

## Customer voice
| Source | What it gave | Status |
|---|---|---|
| Flipkart review pages, 32 listings, 3 sorts x up to 12 pages (`raw/flipkart/2026-11-29/reviews-*.json`) | 1,427 unique reviews after de-duplication of variant listings; location (city, state) shown by Flipkart; names removed. 57 excerpts in `customer-voice.md` | O |
| Google autosuggest, 29 seed queries, gl=in (`raw/search-suggest/2026-11-29/google-autosuggest-in.json`) | Intent phrases (gym, kids, running, diabetic, "without sugar", "without artificial sweeteners or stevia", "side effects") | O (suggestions are rank-ordered, not volumes) |
| Reddit, Quora, Instagram comments, YouTube comments, Amazon reviews | | B |

## Regulatory
| Source | What it gave | Status |
|---|---|---|
| https://delhihighcourt.nic.in/app/showFileJudgment/58731102025CW163032025_193432.txt (Dr Reddy's v Union of India, 31.10.2025) | FSSAI orders of 14.10.2025 and 15.10.2025 and communication of 23.10.2025; embargo on the word ORS "whether as a standalone term or in combination with any prefix/suffix in the naming of any food product"; "high-sugar electrolyte drink can worsen dehydration" reasoning; drug-licensed ORSL product excluded | O |
| LiveLaw, Bar & Bench, Medical Dialogues, The Week, SCC Online (news) | JNTL (ORSL) stock disposal refused 12.11.2025; hearing 9.12.2025; FSSAI rescinded earlier orders of 14.7.2022 and 2.2.2024 | S; nothing found dated 2026 |
| https://www.fssai.gov.in/upload/uploadfiles/files/FAQs_Licensing_Registration_26_07_2022.pdf Q71, Q84 | Contract manufacturing needs a **Relabeller** licence at head office | O |
| https://foscos.fssai.gov.in/assets/docs/fbo/Relabeller.pdf | Relabeller application steps; "Fee: Rs 100 to 7500 per year" | O |
| ICAI compilation of GST Notification 9/2025-Integrated Tax (Rate), amended to 30-04-2026 (cloudfront URL in `research/countries/india.md`) | 2106 food preparations in Schedule I (5%); 2202 10, 2202 99 90, caffeinated beverages in Schedule III (40%) | O |
| FSSAI Health Supplements / Nutraceuticals Regulations 2022 (search results) | Category exists; whether a sachet electrolyte mix falls under it was **not found** | S |
| Country rules (Legal Metrology, ASCI, CCPA, E-Commerce Rules, DPDP) | Reused from `research/countries/india.md`; not re-opened | O (earlier) / B |
| US class actions against Liquid I.V. ("sugar free" with allulose), LMNT ("All Natural", "clean"), Gatorade ("hydrates better than water") (search) | Claim-risk precedent abroad; no ASCI electrolyte ruling found | S |

## Market, demand, cost
| Source | What it gave | Status |
|---|---|---|
| https://deepmarketinsights.com/vista/insights/electrolyte-hydration-drinks-market/india | USD 91.28M (2025), CAGR 9.88%; snippet had USD 63.17M | O (inconsistent) |
| https://entrackr.com/fintrackr/fastup-parent-fullife-healthcare-controls-losses-by-39-in-fy24-8849220 | Fullife FY24 revenue Rs 188 crore (FY23 Rs 171 crore), loss down 39% | O |
| https://entrackr.com/fintrackr/wellbeing-nutrition-claims-rs-170-cr-revenue-in-fy25-retail-share-at-25-9765078 | Wellbeing Nutrition FY25 about Rs 170 crore claimed, loss over Rs 30 crore | O |
| https://m.thewire.in/article/ptiprnews/indias-rtd-beverage-boom-health-convenience-and-quick-commerce-redefine-refreshment-unveils-redseer-report | Redseer PR 2025-09-04: online RTD market grew 52% YoY (the Rs 700 crore functional-beverage figure seen in a snippet was not on the opened page; not used) | O |
| https://www.deloitte.com/in/en/about/press-room/indias-fitness-market-to-double-by-2030-per-a-deloitte-and-hfa-report.html | 12.3M fitness members 2024, 0.8% penetration, 23.2M by 2030 | O |
| https://theprint.in/ground-reports/indias-marathon-culture-is-changing/2565482 | "2.5 million people participate in at least one race annually" (Procam director) | O |
| Tata Mumbai Marathon 2026 (69,100 runners expected), Hyderabad, Delhi Half, Chennai counts; IMD heatwave counts (536 days in 2024) | Demand context | S |
| https://www.indiamart.com/merit-healthcare-new-delhi/electrolyte-powder.html | Electrolyte powder Rs 120/kg, MOQ 300 to 500 kg, pack sizes 21.8 to 105 g | O |
| https://dir.indiamart.com/impcat/{sodium-chloride, potassium-chloride, sodium-citrate, magnesium-citrate, citric-acid, stevia-powder, dextrose-monohydrate, electrolyte-powder}.html (`raw/cost/2026-11-29/im_*.html`) | Bulk ingredient price ranges (Rs per kg) | O (listings, unverified sellers) |
| Packer names on Flipkart labels: Thycure Pharma (UP&RUN), Lumenar Lifecare LLP (Supply6), Halewood Laboratories (PII), UTH Beverage Factory (XLR8), Fullife Healthcare (Fast&Up), Wellversed (own) | Evidence that FSSAI-licensed co-packers serve these brands; licence numbers **not verified** on FoSCoS | O (label text) |
| https://differ.blog/p/top-beverage-manufacturing-companies-in-india-for-energy-drinks-and-el-762349 ; Nutraway Healthcare and Foodsure pages | Co-packer name lists (Ancient Nutrients, Nutravends, Riso Food and Nutraceuticals, Venistro Nutralife, Neiss Wellness, Akums, Ve-Nutra, Powerbrands, Nature-Vedic, Asterin; Nutraway claims WHO-GMP and FSSAI) | O (marketing claims, unverified) |
| https://website.rbi.org.in/documents/d/rbi/HSIS202425_T104 | Page opened, but showed the RBI rates ticker (INR/USD 92.9139), not the heatwave table | O (FX only) |
| Stick-pack film and contract filling charges, flavour house prices, co-packer sachet quotes | **Not found**; no public rate card | B / Unknown |
