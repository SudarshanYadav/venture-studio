# Lavan (working name "maximus"): visual benchmark and the bar for the home-page rebuild

Date: 2026-12-07 | Author: Art Director | Step 1 of 4 (benchmark, renders, mood stock, page spec) | Status: **DRAFT working document**, internal.
Visual board for the founder: `benchmark.html` (open locally). Scores: `scores.csv`. Method and raw output: `calc/`.
Screenshots in `screens/` are **internal reference only** (see `screens/README.md`). Do not copy assets, text, layouts or pack designs from any brand below.

**Founder input applied (2026-12-07, via the CEO):** light paper carton, logo with the level ring. Round-6 "approve the look" was not answered explicitly; round 6 is the working direction.

## 0. Right job, right order? (pushback)
1. Benchmarking first is right. It shows where we lose: imagery and product presence, not type or colour.
2. **Renders before the rebuild are the right order, but renders cannot reach the bar alone.** Every top benchmark wins on *real* photography of the product in use (Graza, Athletic, Sleepy Owl). Renders get us to about 4 out of 5 on imagery and still FAIL quality bar W2, W11, W12, B11 and A2. The real unlock is a **printed carton mock-up plus a few real filled sticks, shot on a phone in daylight** (about ₹2–5k of printing, needs founder OK). Do it alongside step 2, not after it.
3. **Renders need inputs we don't have yet:** carton dimensions and dieline, stick dimensions (4–6 g fill sets the size), back-panel layout for the FSSAI elements, and final flavour art. I'll build the render scene parametrically, so a renamed brand (trademark still open) or resized carton is a re-run, not a rebuild. The Brand Strategist and the Flavour and Product Developer should fix the carton and stick dimensions before I start finals.

## 1. What was benchmarked and why
Visited 2026-12-07 with Playwright (plain headless Chrome, default user agent, no evasion) at 1366x768 and 390x844, top and full page (full pages capped at 9,000 px).

| Brand | Why it is on the list | Capture notes |
|---|---|---|
| Humantra (gethumantra.com) | Direct genre reference the founder named | Desktop page scrolls inside a container, so the desktop full-page and coverage are invalid. Used the mobile capture plus the founder's 2026-12-07 screenshot. A geo pop-up covers the fold. |
| HydraSalt (Wellbeing Nutrition collection page) | Closest Indian stick-format rival | The brand has no single product home page; the collection page is what a buyer lands on. |
| Liquid I.V. (liquid-iv.com, US) | Category leader in sticks (HUL) | US site; the Indian storefront was not checked |
| Olipop | Drink DTC known for art direction and type | Holiday BOGO hero on the day of capture |
| Graza | The current reference for food DTC art direction | Video hero |
| Athletic Brewing | Drink DTC with strong product photography | Alcohol-adjacent category; studied for photo craft only |
| Minimalist | Indian D2C whose proof sits in the product name | Home page is a commerce carousel |
| The Whole Truth (added) | Indian food brand whose voice and disclosure are the design | |
| Sleepy Owl (added) | Indian drink brand with strong pack-plus-glass photography | |

Several heroes were seasonal promos on the capture date (Olipop, Liquid I.V., Humantra, Athletic). Scores judge what was live that day.

## 2. Scores (0 to 5; anchors in `calc/rubric.md`)
P = my score. B = a blind second scorer: a fresh Claude Code instance with no studio context, given only shuffled, letter-coded screenshots with the header and logo band blurred, plus the anchors. Pack logos inside photos could not be blurred. d5 (motion) comes from a script probe (`calc/motion.js`), the same for both scorers. Each score's one-line reason and the screenshot it cites are in `scores.csv` (notes column).

| Site | d1 imagery | d2 type | d3 layout | d4 colour | d5 motion | d6 copy | d7 proof | d8 product | d9 conversion | d10 distinct | Total P | Total B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Ours (current)** | **0** | 3 | **2** | 3 | 4 | 3 | **2** | **2** | **1** | **2** | **22** | **28** |
| Graza | 5 | 5 | 5 | 4 | 2 | 5 | 4 | 3 | 2 | 5 | 40 | 32 |
| Olipop | 3 | 4 | 4 | 4 | 2 | 3 | 3 | 4 | 3 | 4 | 34 | 32 |
| Athletic Brewing | 4 | 3 | 3 | 3 | 3 | 3 | 3 | 5 | 3 | 3 | 33 | 30 |
| The Whole Truth | 2 | 4 | 4 | 3 | 2 | 5 | 4 | 2 | 2 | 4 | 32 | 31 |
| Minimalist | 3 | 2 | 2 | 3 | 2 | 4 | 4 | 4 | 3 | 3 | 30 | 27 |
| Sleepy Owl | 4 | 3 | 3 | 3 | 1 | 3 | 3 | 4 | 3 | 3 | 30 | 24 |
| Humantra | 3 | 3 | 3 | 3 | 4 | 2 | 2 | 4 | 3 | 2 | 29 | 31 |
| Liquid I.V. | 3 | 3 | 3 | 3 | 3 | 2 | 2 | 4 | 3 | 2 | 28 | 28 |
| HydraSalt | 1 | 1 | 1 | 2 | 4 | 1 | 1 | 3 | 3 | 1 | 18 | 21 |
| **Benchmark median (P)** | 3 | 3 | 3 | 3 | 2 | 3 | 3 | 4 | 3 | 3 | **30** | **30** |

**Where we lose, and by how much (P vs the median):** imagery −3, product presence −2, conversion path −2, layout −1, proof −1, distinctiveness −1. We are at the median on type, colour and copy, and above it on motion (we have none, which is restraint by default, not by design). Only HydraSalt scores lower than us. Both scorers rank us 9th or 10th of 10 on imagery and product presence.

**Photo coverage of the first three viewports** (script, union of visible raster image, video and CSS-background boxes; desktop / mobile %): ours **0 / 0** (only SVG); Sleepy Owl 73 / 46; Minimalist 60 / 65; Liquid I.V. 61 / 63; Olipop 60 / 60 (mostly raster illustration, a limit of the method); Humantra n/a / 58; Athletic 47 / 41; Graza 46 / 53 (100% in the hero, then type-led sections by design); The Whole Truth 38 / 32; HydraSalt 30 / 22. My rule T1 asks for at least 50%.

**Scorer disagreements of more than 1 point:**
- *Ours, layout (P 2, B 4):* the blind scorer liked the section-colour variety. I hold 2. The page repeats the same card row three times and uses dashed placeholder boxes (rules T4 and T6.3).
- *HydraSalt, proof (P 1, B 3):* the blind scorer counted the star ratings on the cards. I discount them because the copy makes performance claims ("peak performance, recovery"), which is the opposite of the honest proof we want.
- *Graza, copy (P 5, B 3):* the blind scorer read the hero line "makes everything better" as generic, which is fair. I weighted "Olive oil so fresh, you can taste it" and the product names Drizzle, Sizzle and Frizzle. Call it 4–5.
- *Sleepy Owl, product (P 5, B 3):* the blind scorer was right that the mobile hero is a carousel slide with a smaller pack. I lowered mine to 4.

## 3. The moves that make them premium (each tied to a screenshot)
| # | Move | Where seen | What it does |
|---|---|---|---|
| M1 | **Product in use, full bleed, hands and food, warm side light** (not a packshot) | `screens/graza-d-top.png` | Sells a ritual. The product is a prop in real life, and the light is window-side and warm. |
| M2 | **Pack plus prepared drink, studio-lit with condensation on the glass only** | `screens/athletic-d-top.png`, `screens/sleepyowl-d-top.png` | The product is huge and legible on a phone, and the drink proves what it becomes. Athletic uses one soft key with a real contact shadow. |
| M3 | **Display type at poster scale** (72–120 px desktop) with one quiet text face; a wordmark band as a section | `screens/crops/graza-fresh-headline.jpg`, `screens/crops/graza-wordmark-products.jpg` | Gives confidence and rhythm. Type works as an image between photo sections. |
| M4 | **Every section has a different structure** (full-bleed, split, product trio on a textured ground, marquee band, photo grid) | `screens/graza-d-full.jpg`, `screens/olipop-d-full.jpg` | Kills the template feel. Whitespace is uneven on purpose. |
| M5 | **Specific, checkable fact in a thin strip** ("Now serving olives from Andalusia, Spain / Harvesting season: October–January") | `screens/crops/graza-harvest-strip.jpg` | Proof as craft, not as badges. For us: per-stick mg, once lab-measured. |
| M6 | **The number lives in the product name or image** ("2.5% Lip Mask", "9g fiber" badge on the photo) | `screens/crops/minimalist-hero.jpg`, `screens/crops/olipop-fiber-in-image.jpg` | Makes the measurable fact the hero. For us: sodium mg per stick on the pack front and in the hero, after formulation. |
| M7 | **Product range as a trio on one surface, same light, same angle** | `screens/crops/graza-wordmark-products.jpg` | Shows a range calmly. Our three flavours as three real sticks or cartons in one grid. |
| M8 | **A voiced headline that would be false on a competitor's page** ("Real food is flawed.") | `screens/wholetruth-d-full.jpg` | Copy works as identity. |
| M9 | **Ingredients and nutrition handled as an editorial object**, not a grey table (front-of-pack disclosure, annotated) | `screens/wholetruth-d-full.jpg`, `screens/crops/minimalist-hero.jpg` | Turns the boring legal block into trust. |
| M10 | **Product shown in use in context** (sear, grill, bake next to an in-use photo) | `screens/crops/graza-uses-photo.jpg` | Shows when you would use it, without claims. For us: desk, commute bag, travel, a kitchen counter. |

**What to avoid (also seen):** CGI fruit and ice splashes (`liquidiv-d-top.png`, `sleepyowl-d-top.png`); promo-only heroes and pop-ups covering the fold (`humantra-m-top.png`); unverifiable counts ("1,000,000+", "38,000 5-star reviews"; `athletic-d-top.png`, `humantra-m-full.jpg`); SEO headlines and text walls (`hydrasalt-d-full.jpg`); mobile hero crops that lose the product (`graza-m-top.png`); motion everywhere (Sleepy Owl runs 88 animations at once, and 6 keep running under reduced motion; `calc/motion.json`); fully rounded pill buttons, which Liquid I.V., Athletic and our page all use.

**No benchmark puts price in the mobile hero.** Our quality bar W3 still requires it. That is a chance to beat all of them on conversion (d9), once the founder sets the price.

## 4. The bar for us
**Targets per dimension** (sign-off needs every one met, re-scored by both scorers on the built page):

| d1 imagery | d2 type | d3 layout | d4 colour | d5 motion | d6 copy | d7 proof | d8 product | d9 conversion | d10 distinct | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| **4** with renders and mood stock; **5** after a real shoot | 4 | 4 | 4 | 4 | 4 | 4 (needs lab mg values) | **5** | 4 (needs price) | **5** | **≥ 42 / 50** (median 30, top 40) |

That beats the median everywhere and matches or beats the top benchmark on product presence, motion and conversion. The human blind tier test (W20) remains the real gate; I have not run it.

**Five moves we adopt**
1. **Hero = our light-paper carton plus three sticks in context** (a desk or kitchen counter by a window, about 45° soft key, 85–100 mm, 3/4 view), legible on a 390 px screen, and labelled "Render of the planned pack" until real photos exist (M1, M2).
2. **The flavour system as real objects** is our one memorable thing: three sticks (nimbu, orange, aam panna) with the level ring at three fill levels, shot as a calm trio and a top-down flat-lay grid. Colour lives on the pack, not as page washes (M7, M6).
3. **Poster-scale display type** with a stated modular scale (ratio 1.333): desktop hero at least 96 px, mobile at least 44 px, tracking −2%, and one wordmark band section (M3).
4. **Four or more distinct section structures:** a full-bleed photo hero; an asymmetric split; a flat-lay grid; a single big-number section ("20 sticks", and mg per stick once measured); an editorial two-column ingredients section (M4, M9).
5. **One thin fact strip** under the hero with checkable statements only, e.g. "20 sticks / 250–300 ml each / ships after FSSAI licence" (slashes or line breaks, no middle dots), and the mg numbers once lab-measured (M5).

**Five tells we remove**
1. Flat SVG cartons, sticks and how-to drawings standing in for imagery (0% photo coverage today).
2. Dashed placeholder boxes and every bracketed placeholder (`[mg]`, `[founder's call]`, `[x] days`). Use honest copy instead ("Price announced before the first batch", "Per-stick values published after the lab report").
3. Pill CTAs (`border-radius: 999px`); see proposal B2.
4. The same card row three times in a row (ways in, flavours, differences), and the outlined-circle feature list.
5. The dev concept toggle bar, and a pre-launch bar that takes four lines of the mobile fold.

## 5. Draft render shot list (step 2; our planned pack only)
Pack per `product/product-spec.md`: **light paper carton** (350 gsm board, tuck-in, 20 sticks upright; dimensions **not yet fixed**); sticks in PET/aluminium-foil/PE laminate with a **matte soft-touch outer** (no foil-look, emboss or window: not planned or costed); **level ring plus wordmark** logo. Label elements (FSSAI logo and number, veg mark, net quantity, MRP, batch, best before) appear only as the Brand Strategist and Flavour and Product Developer place them, and are never invented. Grade: AgX Base Contrast, white balance about 5200 K, slightly warm. Every output is labelled "Render" on the page and in alt text, and logged as `render`.

| # | Shot | Angle and lens | Light | Props (3 or fewer, no brands) | Crops | Notes |
|---|---|---|---|---|---|---|
| R1 | **Hero:** carton plus three fanned sticks on a pale wood or stone desk by a window | 3/4, 15° elevation, 90 mm | Soft window key from camera-left at 45°, raised 35°, 5200 K; white bounce card right; real contact shadow | Steel tumbler (empty or out of focus), notebook, pen | 4:5, 16:9, 1:1; pack in the centre-third safe area | Carton front legible at 390 px |
| R2 | **Range flat-lay:** 3 cartons plus 9 sticks on a grid | 90° top-down, 50 mm | Large soft overhead plus window fill; gentle shadows | None | 1:1, 4:5, 3:2 | The level ring reads as a system |
| R3 | **Stick macro:** tear notch and matte texture, a little powder on a dark slate | 3/4, 10°, 100 mm macro, f/5.6 | Hard-ish raking light from the left, warm (the one hard-light variant) | Slate only | 4:5, 1:1 | Powder colour neutral or off-white until a sample exists |
| R4 | **Desk:** one stick beside a laptop edge and a glass | Eye level, 40 mm | Window key | Laptop edge (no logo), glass of plain water | 16:9, 4:5 | Water stays clear; no liquid colour |
| R5 | **Commute bag:** sticks in the front pocket of a plain canvas tote | 3/4, 25°, 50 mm | Daylight, overcast-soft | Unbranded tote, keys | 4:5, 1:1 | |
| R6 | **Travel:** carton and two sticks next to a folded shirt in an open cabin bag | Top-down 70°, 35 mm | Window daylight | Unbranded bag, shirt | 16:9, 4:5 | |
| R7 | **Prepared glass:** a stick torn open beside a glass; the glass **out of focus** (f/2, 85 mm) | 3/4, 10°, 85 mm | Window key, back-rim light for the glass | Glass, spoon | 4:5, 16:9 | **No liquid colour until a real dated sample is photographed in daylight**; condensation on the glass only, droplets 0.5–3 mm, clustered with 2–3 run streaks |
| R8 | **Catalogue cut-out:** carton front, plain backdrop | Straight-on, 5°, 100 mm | Even soft light (the one plain shot) | None | 1:1 | For the offer block only, never the hero |

**Excluded from renders:** hands and people (rule T2: real people with a release only), gym or sport cues, ice and fruit splashes, any other brand's product.

## 6. Draft mood-stock shot list (step 3; no product, no people touching anything of ours)
Sources: Unsplash, Pexels, Pixabay (licence page read and dated at download), plus Poly Haven and ambientCG for HDRIs and textures. Each file gets a row in `ventures/lavan-electrolyte/art/image-licence-log.csv`; visible third-party brand must be **n**. The CEO approves the list before use.

| # | Mood | What to look for | Reject if |
|---|---|---|---|
| S1 | Indian morning light through a window onto a desk or kitchen counter | Warm side light, no people, plain surfaces | Logos, Western-only interiors |
| S2 | Commute: Mumbai local or Bengaluru metro platform, or an auto-rickshaw street, early light | Place and movement; people small or blurred | A recognisable face in the foreground (no release for an implied link) |
| S3 | Travel: train window, airport gate seating, a hill road | Light, horizon, texture | Airline or brand logos |
| S4 | Indian glassware and steel: tumblers, a matka, a nimbu cut on a board | Real kitchen texture for section grounds | Branded items; staged fruit splash |
| S5 | Textures: handmade paper, stone, terrazzo, linen (Poly Haven or ambientCG, CC0) | Grounds for render backdrops | Anything not CC0 |
| S6 | HDRI: an interior with a large window, daylight (Poly Haven, CC0) | For render lighting | n/a |
| S7 | People in context (optional, mood only): a 25–40 adult at a desk or on a commute, never holding a drink or anything of ours | One frame only, used away from the product | Gym kit, sweat, athletes, laughing-group stock, any implication they use the product |

## 7. What the brand system needs to change to hit the bar (proposals for the Brand Strategist; the founder decides)
- **B1. Type.** Bricolage Grotesque plus Instrument Sans is competent (we score at the median on type), but both are among the most-used open fonts on 2024–26 startup pages, which feeds the "made by Claude" read. Proposal: run a specimen on the real hero copy against two alternatives. (a) Bricolage at its condensed width, used at poster scale with tight tracking (smallest change). (b) A serif or condensed display with more voice, in the way Graza pairs a condensed serif with a plain text face, chosen to match the carton wordmark. (c) The current pairing as control. The site and the carton must share the display face. I recommend testing, not deciding blind.
- **B2. Buttons.** Replace pills with a shape drawn from the mark: a square-cornered (2 px) ink button, with the level ring used once as an active or confirmation state. One primary style, one text-link secondary.
- **B3. Palette use.** Keep the six colours, but stop using the flavour colours as section fills. They belong on the pack and in the photos (Olipop and Graza tie colour to product). The cream paper `#F6F1E7` plus ink sits on the banned "cream plus accent" cluster. Consider a cooler off-white for the page while the carton stays light paper as decided, and let photography carry the warmth.
- **B4. Mark.** The level ring is the strongest asset. Make it the flavour code on real sticks (three fill levels) so the memorable thing is a physical object, not a diagram.
- **B5. Pack inputs before final renders:** carton and stick dimensions, dieline, back-panel layout for the FSSAI elements and a flavour art file. Without them, renders risk showing a pack we won't print.

## 8. Verification and limits
- Captures: `calc/capture.js`, coverage in `calc/cov-a.json`, `cov-b.json`, `cov-ours.json`; motion `calc/motion.js` gives `calc/motion.json`; scores `calc/score.py` gives `scores.csv` and `calc/summary.txt`; blind input `calc/rubric.md`, key `calc/blind-key.json`, raw output `calc/blind-scores-raw.csv`.
- Coverage counts raster illustration as "photo" (this inflates Olipop) and ignores text overlays. Humantra desktop coverage is invalid (inner scroll container). Full pages are capped at 9,000 px.
- The blind scorer is another Claude model instance, not a human. It can share my biases, and pack logos inside photos were visible. **W20 (human blind tier test) has not been run.**
- Motion was probed by script only. I did not watch the pages, and I ran no `review-animations` pass on benchmarks.
- No asset from any benchmark is used anywhere outside this internal folder.
