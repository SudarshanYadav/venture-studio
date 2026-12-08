# Pack A "Quiet Ledger": layout match to Humantra, filled with our identity (INTERNAL CONCEPT, DRAFT)

Date: 2026-12-08 | Owner: Art Director | Founder pick: concept A, laid out like Humantra's pack. An exact copy was declined (CLAUDE.md §7); the founder agreed to a layout match.
Name "maximus" is an uncleared placeholder (RED on the name check). Label values are dummies from `product/label-draft.md`. Every image of the pack is a **Render**, not a photograph.

## 1. What we could see of Humantra's pack (read first)
| Source (all internal only, never in our pages, renders or ads) | What it shows | Usable for |
|---|---|---|
| **S1** `brand/benchmark/screens/humantra-d-top.png` (our Playwright capture, 1366 x 768, visited 2026-12-07), crop saved as `internal-distance/H1_carton-front_from-benchmark-d-top.png` | **Clearest view.** One carton front, near-frontal, about 150 x 250 px on screen (Dubai-it limited edition, "30 sachet" pack) | Front zones, proportions, perforation and thumb tab, label stack, vertical count column |
| **S2** `brand/benchmark/screens/humantra-m-top.png` (390 x 844, same day) | Same carton, smaller | Confirms S1 |
| **S3** `research/raw/founder-screenshots/2026-12-07/humantra-home.webp` (founder, 587 x 2000) | Six flavour cartons at about 40 px wide in the flavour row, starter-pack tiles, subscription tile with 6 cartons at an angle, sticks in a bag | Range logic, stick layout, starter kit. Too small for any detail |

**Could not observe:** the inside (how sachets sit, any tray or insert), the back panel, the sides in detail, the top, the bottom, the inside print, the finish (matte vs gloss, board texture), dimensions, the sachet back, the typeface name. Humantra's product pages returned **HTTP 403** to our headless browser on 2026-12-08 (gethumantra.com and humantra.co.uk), so no product-page images were fetched; I did not work around the block. The founder's screenshot is a home page, not a pack view, as the CEO noted.

**How I filled the gaps:** front = measured from S1 (positions as fractions of front height, ±2% at that resolution). Everything I could not see is **ours by design**, built from our own files (`product/label-draft.md`, `product/packaging-formats.md` section 00, concept A in `brand/packaging/teardown.md`), not guessed from Humantra. Each row below is tagged **O** (observed, with source) or **I** (inferred from what is visible).

## 2. Matched (layout and structure, not protectable) vs ours
| # | Element | Humantra (observed) | Tag, source | Pack A (ours) |
|---|---|---|---|---|
| M1 | Format | Upright tuck carton, front about 0.59 W:H, sachets standing | O, S1 (ratio measured); sachets standing **I** | Same type. **81 x 114 x 66 mm** (0.71 W:H) kept from `packaging-formats.md` s.00: 30 sticks in 2 columns needs the width. Not matched on ratio |
| M2 | Opening | Horizontal perforation across the front at 50.6% of height, with a semicircular thumb tab rising from it (about 20% of width) | O, S1 | **Matched:** perforation at 50.6%, tab 20% of width. Our tab is left in paper so it shows against the colour field |
| M3 | Tear-away continues on sides | Not visible | I | Diagonal side perforation from the front tear line to 12 mm below the back top edge, so the top front tears off as a dispenser and the lid stays hinged to the back. Needs a structural designer |
| M4 | Front zones | Upper half = art field, lower 40% = label block | O, S1 | **Matched positions.** Upper field = flavour colour; lower = the paper carton itself |
| M5 | Art slot | Upper field carries a centred graphic (edition lettering on S1; teal ground on most flavours in S3) | O, S1, S3 | **Our level ring** in that slot, ring level = flavour (round 6), blind-embossed (concept A) |
| M6 | Label block margins | Inset panel, left margin about 8%, flush right, bottom margin 6% | O, S1 | Left margin and stack start matched; **no sticker panel** (see D2) |
| M7 | Vertical column | Narrow left column, hairline divider, count set vertically ("30 SACHET ... PACK") | O, S1 | **Matched:** hairline + vertical "30 sticks x 5 g" |
| M8 | Stack order and sizes | Wordmark (largest, about 60% of block width) / one-line descriptor / flavour tags / two lines of body / net quantity line | O, S1 | **Matched order and relative sizes:** ring + wordmark (about 80% of text width) / name of food / one flavour chip / two lines / net quantity |
| M9 | Flavour code | Coloured tags in the label block | O, S1 | One chip in the flavour colour with the flavour name |
| M10 | Range logic | Same layout, one variable per flavour | O, S3 | Same: colour field, ring level and chip change; nothing else |
| M11 | Starter-kit feel | Two cartons + glass bottle | O, S3 | Insert card ("day one" + how it works) and the lid tracker. No bottle (not costed; D5 in the teardown) |
| M12 | Stick | Flavour-coloured stick, mark at the top, lighter lower part | O, S3 (about 12 px wide) | Colour top 56% / paper bottom split matched. **Round-6 layout kept:** brand horizontal at the top, flavour at the foot (round 6 removed the vertical wordmark to keep distance from both rivals) |
| M13 | Finish | Matte look in photos | O (look only), S1; material not knowable | Textured uncoated board, soft-touch feel, blind-embossed ring: our BETTER spec, not inferred from theirs |
| M14 | Back, sides, top, inside | Not observed | n/a | Ours entirely: back = label-draft content; right side = licence, addresses, barcode, veg mark; left side = flavour name + ring; top = mark; lid inside = 30-dot tracker; bottom = "Product of India" |

## 3. Deliberately different (distance levers)
| # | Theirs | Ours | Why |
|---|---|---|---|
| D1 | Wordmark in heavy condensed capitals | Lowercase "maximus" in Bricolage Grotesque with the level ring | Name and logo are never copied |
| D2 | Coloured carton with a white sticker-like label panel | Light paper carton (round 6); colour only in the top field and chip | Inverts their colour logic; our decided material |
| D3 | House teal on most flavours, edition art in the field | Field in our flavour colour (nimbu, orange, aam panna, round-6 values); ring in the field | Their colours and art are never copied |
| D4 | Monospace flavour tags, several per pack | One chip per carton, set in our display face | Monospace data labels are on our banned list (T6.8) |
| D5 | Descriptor "Zero Sugar Daily Hydration Drink" | "Instant drink mix, lime-lemon flavour" (label-draft name of food) | Their copy is never used; "hydration" and "zero sugar" are banned for us (CLAUDE.md §7, label-draft s.2) |
| D6 | "H" monogram square and vertical name on the stick | Ring + horizontal wordmark (round 6) | Their distinctive stick motif |

## 4. Distance check (would a shopper mistake ours for theirs?)
Sheets (internal only, `internal-distance/`): `distance-v1.png` (flat fronts vs their S1 carton: full size, shelf size, blurred, greyscale), `distance-v2-renders.png` (A1 and A4 renders vs S1), `distance-v3-nearest-flavour.png` (our nimbu vs their standard **Pineapple** carton from S3, the nearest colour pairing; theirs is about 40 px wide in the source, so very soft).
- **Against the carton we can actually see (S1): not mistakable** in colour at any size. Theirs reads as a dark carton with a white label stuck on it and a heavy black wordmark; ours as warm paper with a bright flavour block and a big ring. Blurred, the ring is the one shape still visible, and they have nothing like it.
- **Against their yellow Pineapple carton (S3): close at a blurred glance.** Both can read "yellow top, light bottom". What separates them up close: the ring, our stack sitting on paper (no inset white panel with colour margins), the lowercase wordmark and a different name. A shopper reading the pack will not confuse them; a peripheral glance could associate them. **This is the closest pairing and the main residual risk.** Our nimbu yellow comes from round 6 (set before this job), not from their pack.
- **In greyscale (layout only): the zoning matches**, as agreed: tear line with a tab at mid-height, vertical count column, wordmark-led stack. That layout family is shared by many stick and sachet cartons.
- **Most specific borrowed detail:** the vertical count column with a hairline (M7), then the thumb tab. If more distance is wanted, drop M7 first (one line in `pack_a_art.py`), then give nimbu a deeper or greener yellow (a Brand Strategist call).
- **Fixes made before delivery:** front left as designed (no element judged too close on its own); round 6's stick fix kept (no vertical wordmark, D6). Recorded the Pineapple risk instead of changing the brand colour without the Brand Strategist.
- **Verdict:** not mistakable when read; associable at a blurred glance for nimbu only. **Not a legal opinion:** trade dress and passing-off are for the trademark attorney (ORG.md next step 12b) or the IP review proposed in 16c, ideally with real packs side by side (the 4 to 6 reference packs awaiting founder OK).

## 5. Label content check
All text comes from `art/renders/scripts/brand_config.py` (PACK_A, FLAVOUR_FOOD_NAME, INGREDIENTS, NUTRITION, LABEL), copied from `product/label-draft.md`. A script comparing each string with the draft: all match except five intentional edits: (1) "Best before: 12/2027" uses the draft's own dummy value instead of its bracket; (2) the "(dummy)" tags and (3) "(if declared)" on potassium and magnesium are dropped from the printed text; (4) the orange and aam panna food names and ingredient lines are built from the draft's variant lines; (5) **orange and aam panna reuse the nimbu nutrition table** as dummy values (the draft has only nimbu; aam panna sodium would differ). Front-panel lines "30 sticks, one flavour, one carton a month." and the lid's "mark one each day" are mine: usage wording that the food-law professional should clear (the teardown flags "one a day for a month" the same way).
FSSAI logo: a plain "fssai" box stands in for it; the real logo goes in only with a real licence. Barcode: EAN-13 drawn from the dummy 890000000000 with a computed check digit; no GS1 number exists.

## 6. Open risks
- Front ratio differs (0.71 vs their 0.59), so the "look" is shorter and wider than theirs. Making ours taller means 3 x 10 or a smaller stick, which is a Product Developer call.
- The tear-off dispenser and the hinged lid together need a structural designer and a printed white dummy; the diagonal side perforation is my inference, not observed.
- Board finish, emboss depth and perforation strength are untested. Printer quote and a hand sample are the only real check.
- Renders do not pass quality bar W2, W11, W12, B11, B12 or A2 and never run as ads.
