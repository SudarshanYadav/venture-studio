# Lavan home page: page spec (DRAFT, pending founder approval)

Date: 2026-12-08 | Owner: Art Director | Builder: Developer, **only after the founder approves** `proposal.html` | Status: **DRAFT, internal concept.**
Name "maximus" is an uncleared placeholder (RED on the name check); every string that shows the name reads it from one config value.
Every product image is a **render** of the planned pack A, labelled "Render" on the image and in `alt`. Renders do not pass quality bar W2, W11, W12, B11, B12 or A2 and never run as ads.
Price: ₹2,100 for 30 sticks is the **founder's working price**; the page reads it from one config value and the founder sets the real one. Label and nutrition values are dummies or draft targets until a lab report exists.

Direction: **A "Desk Ledger"** with B's "What's inside" section (founder to confirm, question 1).
**The one memorable thing:** the month in a box: a carton of 30 sticks whose front tears off into a desk dispenser and whose lid carries 30 dots to mark off. Everything else stays quiet.
**Chanel test (removed before handing over):** a marquee band of flavour names between sections 4 and 5. It repeated what section 4 already says and competed with the lid.

## 1. System

### Grid and spacing
- Desktop: 12 columns, max content width 1240 px, gutter 24 px, outer margin 64 px at 1366. Mobile: 4 columns, gutter 16 px, margin 16 px.
- Spacing base 8 px. Section padding varies on purpose (listed per section); never one value down the page.
- Text left-aligned everywhere. Centred text: none.

### Type (founder question 3; recommendation P1)
| Role | Family | Size (scale step) | Weight | Line-height | Tracking |
|---|---|---|---|---|---|
| Hero headline desktop | Bricolage Grotesque | 89.76 px | 700 | 0.98 | -3% |
| Hero headline mobile | Bricolage Grotesque | 50.52 px | 700 | 1.0 | -3% |
| Big number ("30") | Bricolage Grotesque | 212.6 px desktop / 159.5 px mobile | 800 | 0.85 | -5% |
| Section heading | Bricolage Grotesque | 37.9 px desktop / 28.43 px mobile | 600 | 1.05 | -2% |
| Nutrient numbers, price | Bricolage Grotesque, `tabular-nums lining-nums` | 50.52 / 37.9 px | 700 | 1.0 | -2% |
| Lede | Instrument Sans | 21.33 px desktop / 16 px mobile | 400 | 1.45 | 0 |
| Body | Instrument Sans | 16 px | 400 | 1.5 | 0 |
| Fine print, captions | Instrument Sans | 12 px | 400 to 500 | 1.4 | 0 |

- Modular scale, ratio 1.333 from 16 px: 12, 16, 21.33, 28.43, 37.9, 50.52, 67.34, 89.76, 119.66, 159.5, 212.6. No other font sizes in the CSS.
- Two families, three weights in practice (Bricolage 600/700/800 from one variable file; Instrument Sans 400 to 600 from one variable file). Both SIL OFL 1.1, self-hosted WOFF2 (`fonts/` here: Google Fonts latin and latin-ext subsets downloaded 2026-12-08). For the build, subset Bricolage to the opsz and wdth used (the full variable file is 132 KB).
- **Instrument Sans has no ₹ glyph.** Every price and every number is set in Bricolage (its latin-ext file carries ₹). Add a test that the ₹ renders in the brand face, not a fallback.
- Measure: body 45 to 75 characters (`max-width: 60ch` on paragraphs).

### Colour
| Token | Hex | Use |
|---|---|---|
| stone | #ECEAE4 | page ground |
| ink | #14201B | text, primary button, footer ground |
| paper | #F6F1E7 | caption chips, footer text; the carton itself |
| muted | #4A4E46 | fine print only (7.07:1 on stone, 7.55:1 on paper) |
| line | #D5D2CA | table rules |
| nimbu / orange / aam panna | #F2D22E / #EE6A1F / #7BAE3F | flavour chips and the pack only |
Never: colour washes or gradients over photographs, flavour colours as section grounds, white or paper text on orange (fails AA).

### Buttons (founder question 2; recommendation square)
- One primary style: ink ground, paper text, **2 px corner radius** (the carton's corner), min height 48 px, padding 0 24 px, Instrument Sans 600 16 px, price in Bricolage 700. Hover: ground lightens to #24342C in 150 ms ease-out. Focus: 2 px ink outline offset 3 px on stone (paper outline on dark).
- One secondary style: text link, underlined, ink. No pill radius (`999px`) anywhere.
- Primary label everywhere: **"Pre-order for ₹2,100"** (quality bar W4). In the header on mobile: "Pre-order".

### Motion
- One orchestrated moment: the hero image settles on load (opacity 0.92 to 1 and scale 1.02 to 1, 600 ms, `cubic-bezier(.2,.8,.2,1)`), once. Nothing else animates on load or scroll: no fade-and-slide-up, no parallax, no marquee.
- UI motion only on interaction, under 300 ms, ease-out: button hover, FAQ open (height + rotate of a plus to a cross, 200 ms), flavour chip select.
- `prefers-reduced-motion: reduce`: the hero settle and all transitions are removed.
- Run `review-animations` on the build; any "Block" is a fail.

### Accessibility
- Contrast AA on every text pair; hero text over the render measured by script on the built page (see verification). If the hero wall area ever drops below 4.5:1 for the lede, add a 24 px paper caption panel, not a gradient scrim.
- Every render has visible "Render of the planned pack" caption (12 px, paper chip, bottom right) and "Render" at the start of `alt`.
- One `h1`; sections use `h2`. FAQ uses `<details>`/`<summary>` or a button with `aria-expanded`. Flavour picker is a radio group. Visible focus everywhere. Images carry `width` and `height`; everything below the hero is `loading="lazy"`.

## 2. Sections

Copy is a draft: it goes through the copywriting AI-tell check and the claims register (`claims.md`) before build. No health, sport, performance, hydration or "ORS" wording.

### S1 Hero (full-bleed image, type over the calm wall)
```
1366                                                   390
+----------------------------------------------------+ +-----------------+
| (o) maximus            Flavours  What's inside [Pre]| | (o) maximus [Pre]|
|                                                    | |+---------------+|
| Thirty sticks.                [render H1: open     | || Thirty sticks.||
| A month,                       carton, lid up,     | || A month,      ||
| marked off.                    orange carton,      | || marked off.   ||
|                                tumbler, oak desk]  | ||  [render H1m] ||
| Lede, 2 to 3 lines                                 | |+------ Render -+|
| ₹2,100        [Pre-order for ₹2,100]               | | Lede, 3 lines   |
| 30 sticks, incl. all taxes             Render chip | | ₹2,100 [Pre-order for ₹2,100]
+----------------------------------------------------+ +-----------------+
```
- Height: `min(100svh, 860px)` desktop; mobile image 4:5 at full width (390 x 488), copy below it, fold check below.
- Headline: **"Thirty sticks. A month, marked off."** (6 words, W1). Alternate if the founder declines the tracker lead: "Nimbu, orange, aam panna. Thirty of each."
- Lede (19 words, W5): "Sodium, potassium and magnesium in nimbu, orange or aam panna. Tear one into 250 ml of water. Tick the lid."
- Price block: "₹2,100" (Bricolage 700, 37.9 px desktop, 28.43 px mobile) with "30 sticks, incl. all taxes." under it.
- Image slot: `renders/web/H1_hero-open-box-16x9_render.webp` (desktop, `object-position: 62% 55%`), `renders/web/H1m_hero-open-box-4x5_render.webp` (mobile). Alt: "Render of the planned maximus carton, opened, with thirty nimbu sticks inside, beside a closed orange carton and a steel tumbler on a pale oak desk". Crops: 16:9 desktop (products in the right 60%), 4:5 mobile (products in the lower 60%), 1:1 for social (centre on the open carton).
- Mobile fold (measured on the comp at 390 x 844): price bottom 727 px, CTA bottom 718 px: both above the fold (W3).

### S2 Fact strip (type only)
- One row, five cells at desktop (12 columns: 3+2+3+2+2), two rows at mobile: "30 sticks a carton" / "5 g a stick" / "250 ml of water" / "3 flavours" / "Ships after our FSSAI licence is issued".
- Numbers in Bricolage 700 28.43 px, words in Instrument Sans 16 px. No icons, no separators, no middle dots. Padding 24 px top and bottom. Reason for no image: these are checkable numbers and read faster as type.

### S3 The month in a box (asymmetric split; the memorable thing)
```
1366                                                   390
+--------------------------------+-------------------+ +-----------------+
| [render A3: open carton,       |  30               | | [render A3 4:5] |
|  lid with 30 dots, insert card]|  sticks to a      | | 30              |
|  cols 1-7, 5:6                 |  carton. One      | | sticks to a ... |
|                                |  carton to a month| | body            |
|                                |  body             | | (o)(o)(o)... 30 |
|                                |  ●●●●●●●○○○ x30   | | concept note    |
+--------------------------------+-------------------+ +-----------------+
```
- Copy: big "30"; heading "sticks to a carton. One carton to a month."; body "Tear the front away and the carton stands on your desk as a dispenser. Inside the lid, thirty dots. Mark one each day you have one." Fine print: "Tear-off front and hinged lid are a concept: the dieline is not drawn yet." (keep until the Packaging Designer's dieline exists).
- Dots: 30 circles in 2 rows of 15 (the carton holds 2 columns of 15), 14 px, 1.5 px ink stroke, 12 filled. Decorative, `aria-hidden`.
- Image: `img/A3_open-box-tracker_render_nocap.webp` (pack A web export with the burned-in caption cropped off; HTML caption instead). Alt: "Render of the planned nimbu carton with the front torn away and the lid open, showing thirty sticks and a ring of thirty dots inside the lid". Crops: 5:6 desktop, 4:5 mobile, 1:1.
- Padding 120 px top, 96 px bottom (64/64 mobile). Mobile order: image, then text.
- "Mark one each day" is usage wording: the food-law professional clears it before anything is public (flagged in `pack-a/layout-match.md` s.5).

### S4 Three flavours (flat-lay grid)
- Desktop: H2 flat-lay 1:1 in columns 1 to 6; columns 8 to 12 hold three flavour rows. Mobile: image 1:1, rows below.
- Each row: colour chip (12 px square, 2 px radius), flavour name in Bricolage 600 37.9 px, and one line of taste. (The ring reading is left out: on the sticks aam panna's "full" ring is all paper and reads as empty. Brand Strategist to decide how the ring level is described before it goes in copy.) Draft lines (to be checked with the Flavour & Product Developer against `product/flavour-research.md`):
  - nimbu: "Lime and lemon with a pinch of salt."
  - orange: "Orange, a little tart."
  - aam panna: "Raw mango, black salt and cumin."
- "Each carton holds one flavour." (no variety pack in v1; `product/packaging-formats.md`).
- Image: `renders/web/H2_flavour-sticks-flatlay-1x1_render.webp`. Alt: "Render, top down, of three planned stick sachets on pale oak: nimbu, orange and aam panna, each with the level ring filled to a different height". Alternate: `img/A4_flavour-trio_render_nocap.webp` if the founder prefers cartons here.
- Padding 96 / 96.

### S5 Where it goes (editorial photo pair)
- Desktop: text in columns 1 to 3 ("A stick is 5 g and 10.8 cm long. It fits a shirt pocket." measured from the pack spec; confirm the stick size, which is still provisional), mood photo columns 4 to 7 (4:5), render columns 8 to 12 (16:10). Mobile: text, render, mood photo.
- Mood slot: `../stock/web/S1-window-light-desks_unsplash-YlEqSFHPP-o.webp` (Unsplash License, logged in `../image-licence-log.csv`; mood only; never touching or inside the product frame). For the internal concept only, founder-kit shot **S07 "working at a desk"** (AI person, Gemini) may replace it, labelled internally; never public or in ads.
- Render slot: `img/A5_desk-window_render_nocap.webp`. Alt: "Render of the planned orange carton and one stick on a pale oak desk beside a steel tumbler and a notebook".
- Padding 64 / 96.

### S6 How you take it (single big line)
- "Tear. 250 ml. Stir." in Bricolage 700 at 119.66 px desktop (columns 1 to 9) / 67.34 px mobile, with a small detail render in columns 10 to 12.
- Image: **H3 macro of a pack-A stick's tear notch and powder, to be rendered after approval** (the 2026-12-07 R3 macro shows the superseded stick art and must not be used). Until then: crop of `img/A1_hero-3q_render_nocap.webp` on the two sticks. No liquid, no powder colour claims until a real dated sample exists.
- Reason type leads: three words are the ritual; a three-icon strip is a banned tell.
- Padding 160 / 64 (the one place the page breathes).

### S7 What's inside (editorial two-column; from direction B)
- Desktop: A2 back panel render columns 1 to 5 (4:5); columns 7 to 12: heading "Read the back before the front." then a definition list of four rows (Sodium 250 mg, Potassium 100 mg, Magnesium 30 mg, Energy 3 kcal) with numbers in Bricolage 700 50.52 px tabular, then the ingredient list in plain words, then the fine print.
- Fine print, verbatim until a lab report: "Per 5 g stick, nimbu. Draft targets from our formulation brief, not measured. Published values follow the lab report." **Before anything is public, the numbers come from the lab report or the rows are removed** (claims register, W21).
- Ingredient line: "Erythritol, citric acid, salt, potassium chloride, magnesium citrate, lemon fruit powder, lime-lemon flavouring, steviol glycosides (stevia), anticaking agent." Per flavour, from `product/label-draft.md`.
- Image: `img/A2_back-panel_render_nocap.webp`, caption "Render of the planned pack, dummy label values". Alt: "Render of the back panel of the planned nimbu carton, showing the ingredient list and nutrition table".
- Padding 96 / 120.

### S8 Pre-order (offer split)
- Desktop: A1 render columns 1 to 5 (1:1 crop); columns 7 to 11: flavour radio chips (nimbu / orange / aam panna), price "₹2,100" with "30 sticks, incl. all taxes", primary CTA, then the terms as a short list right under the button:
  - "Ships by [date set by the founder]." **Founder input required; do not build with a bracket (W8).** Until it is set, the section shows "Ship date announced before we take any payment" and the CTA joins a no-payment list instead (Developer and Marketing Lead to agree).
  - "Full refund on request, any time before it ships."
  - "If we miss the ship date, you are refunded automatically."
  - "Refunds reach you within N working days." (N set by the founder with the payment provider's timeline.)
- Image: `img/A1_hero-3q_render_nocap.webp`. Alt: "Render of the planned nimbu carton at a three-quarter angle with two sticks in front". This is the page's one product-on-plain-ground shot.
- No countdowns, no "only N left", no pre-ticked boxes (CCPA dark-pattern guidelines).
- Padding 96 / 96.

### S9 Questions (accordion, type only)
- Heading "Questions" columns 1 to 4; questions columns 6 to 12. Draft questions: What is in one stick? How much water? Can I get mixed flavours? (No, one flavour per carton in v1.) When does it ship? How do refunds work? Who makes it, and where is the FSSAI licence? Answers from `product/` files only; anything unknown says so plainly.
- Padding 96 / 96.

### S10 Footer (wordmark band, the only dark section)
- Ink ground. Wordmark set across the full content width (Bricolage 800, sized to fit, about 159.5 px desktop), then seller legal name and address, grievance officer name and contact, FSSAI licence number (once issued), links to shipping, refund, privacy and terms pages, and "Brand name is a working name" while the trademark is not cleared.
- Padding 96 / 48.

## 3. Section rhythm check (T4)
Full-bleed overlay / strip / asymmetric split with big number / flat-lay grid / editorial photo pair / single big line / editorial two-column / offer split / accordion / wordmark band. Ten structures, no three in a row alike.

## 4. Imagery plan and share (T1)
| Slot | File | Kind | Licence row |
|---|---|---|---|
| S1 | H1, H1m (new) | render | added 2026-12-08 |
| S3 | A3 (pack A) | render | pack-A rows |
| S4 | H2 (new); alt A4 | render | added 2026-12-08 |
| S5 | S1 stock; A5 | stock (mood); render | S1 row (Unsplash); pack-A rows |
| S6 | H3 (to render); stand-in A1 crop | render | to add |
| S7 | A2 | render | pack-A rows |
| S8 | A1 | render | pack-A rows |
Measured on the comps (first viewport only): direction A 100% at 1366, 60% at 390. Projected over the first three viewports: about 65% desktop and about 50% mobile; measure on the build with the benchmark coverage script (`brand/benchmark/calc/capture.js`), target 50% or more on both.

## 5. Banned-tells checklist for the build (T6), each must be zero or justified
Pill radius `999px`; dashed or grey placeholder boxes; emoji or line icons as feature icons; three-icon strip; centred sections; gradients or glows as decoration (the proposal's wireframe drawings use two CSS gradients to draw dots and chips; the page must not); visible brackets (W8 grep); cream-with-terracotta; all-caps eyebrows; one accented word in a headline; middle-dot meta strings; "→" on buttons; monospace labels; dev toggles; fruit splash, powder explosion, ice splash, laughing stock people, lab coats, before/after.

## 6. Assets still to make (after approval)
1. H3 macro render (pack A stick tear notch).
2. Clean pack-A web exports without the burned-in caption (re-run `pack-a/scripts/post.py` without the caption step; the `_nocap` crops here are a stopgap).
3. Re-render the pack set after any name, colour or dieline change (`art/renders/scripts/brand_config.py`).
4. Real photographs of a printed carton and filled sticks (founder question 4) to replace H1, A3 and A1 on the public page.

## 7. Verification the Developer runs, and I re-run at sign-off
Playwright screenshots at 390 x 844 and 1366 x 768 (top and full); imagery share per viewport; mobile fold check (price, taxes note, CTA); W8 placeholder grep; greps for `999px`, `dashed`, gradients, `text-align:\s*center`, emoji, `uppercase`; fonts and weights from the network log; type sizes from computed styles against the scale; contrast by script for every text pair including text over H1/H1m; `review-animations` and `web-design-guidelines`; Lighthouse mobile (W13 to W15); compliance grep (ORS, hydrat, cure, treat, boost, energy, detox, immunity, natural, clean, sugar-free, performance, recovery). Note: "Energy (kcal)" in the nutrition list is a label nutrient row, not a claim; it is the only allowed hit for "energy".
