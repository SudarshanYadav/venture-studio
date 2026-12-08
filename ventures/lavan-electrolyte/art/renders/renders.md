# Lavan pack renders: caption list, alt text, T2 check

Date: 2026-12-07. Art Director. **Every image here is a render of a planned pack, not a photograph.** Show the caption "Render of the planned pack" visibly on or beside each image wherever it appears, and keep "Render" in the alt text.
Renders are pre-launch working imagery: they do **not** pass quality bar W2, W11, W12, B11, B12 or A2 (real photos of the real product) and **never run as ads**.

Files: `png/<id>_render.png` (masters, 2000 to 3000 px long side), `web/<id>_render.webp` (1600 px long side, hero at most 200 KB), `contact-sheet.png`.
Grade for the whole set: Cycles, **Khronos PBR Neutral** view transform (chosen over AgX Base Contrast because AgX visibly desaturated the brand yellow and orange; PBR Neutral keeps pack colours within a few RGB steps of the round-6 hex values), key 5200 K white-balanced to 5450 K (very slightly warm), exposure metered so the 99th-percentile luminance sits at 0.80 to 0.93.
Scene source: `scripts/lavan_scene.py` (parametric; brand inputs in `scripts/brand_config.py`; print art from `scripts/make_textures.py`).

## Shot list as rendered (128 spp adaptive, OpenImageDenoise, CPU 4 cores, bpy 5.3)

| ID | File (png/ and web/) | Size | Render time | Lens / angle | Light | Props | Verdict |
|---|---|---|---|---|---|---|---|
| R1 | `R1_hero-desk-3x2_render` | 3000x2000 | 655 s | 90 mm, 3/4, 15 deg elevation, f/8 | Window key camera-left (az -55, el 35), 5200 K, soft; mullion cross for frame shadow; white bounce right | steel tumbler, A5 notebook (edge), pen | **Lead candidate** (3:2 desktop; crop 16:9 from centre) |
| R1v | `R1v_hero-desk-4x5_render` | 2000x2500 | 510 s | same, reframed for 4:5 mobile | same | tumbler only in frame | **Lead candidate** (mobile hero) |
| R2 | `R2_range-flatlay_render` | 2400x2400 | 505 s | 50 mm, 90 deg top-down, f/11 | Soft key az -40, el 45 + bounce | none | Strong: the flavour system as a grid |
| R3 | `R3_stick-macro_render` | 2000x2500 | 246 s | 100 mm, 32 deg, f/5.6 | **The one hard-light variant**: low warm sun 4300 K from the left, on dark slate | slate, neutral off-white powder heap | Good mood; powder colour provisional |
| R4 | `R4_desk-laptop-water_render` | 2560x1440 | 400 s | 40 mm, eye level 16 deg, f/4 | Window key az -55, el 35 | closed unbranded laptop, glass of plain water (clear) | Supporting only: product small |
| R5 | `R5_still-life-linen_render` | 2000x2500 | 444 s | 50 mm, 3/4 32 deg, f/5.6 | Window key az -50 | linen cloth, notebook, pen | **Weak**: the cloth reads as paper; do not use without a rework |
| R7 | `R7_glass-colour-provisional_render` | 2000x2500 | 821 s | 85 mm, 17 deg, f/2 (glass deliberately out of focus) | Side key az -85 + rim light | glass with **provisional very pale tint**, teaspoon | **Hold**: colour provisional, replace with sample. Not for the page until a real dated sample is photographed |
| R8 | `R8_catalogue-cutout_render` | 2000x2000 | 324 s | 100 mm, straight-on 5 deg, f/11 | Two soft side boxes (az -62, +75) on a warm-grey sweep | none | The one plain shot: offer block only, never the hero |
| R9 | `R9_flavour-trio_render` | 2000x2500 | 519 s | 100 mm, 72 deg high angle, f/8 | Window key az -60, el 35 | linen ground | Strong: the three level rings read as one system |

Skipped from the draft list: **R6 travel** (cabin bag and folded shirt need cloth modelling that would look fake at this budget; a real shoot does it better). People and hands are never rendered (T2).
First R9 version (peach marble with grout lines, card-stiff sticks) was rejected and re-rendered on pale linen with more bend and twist in the sticks.

## Captions and alt text (use as given; keep the word "Render")

| ID | Visible caption | Alt text |
|---|---|---|
| R1 / R1v | Render of the planned pack | Render of the planned maximus variety carton with nimbu, orange and aam panna sticks on a pale oak desk by a window, next to a steel tumbler |
| R2 | Render of the planned packs | Render of three planned single-flavour cartons above a grid of nine stick sachets, three per flavour, on a pale stone surface |
| R3 | Render of a planned stick | Close-up render of the crimped top seal of a planned nimbu stick sachet beside a small heap of off-white powder on dark slate |
| R4 | Render of a planned stick | Render of one planned orange stick sachet on a desk between a closed laptop and a glass of plain water |
| R5 | Render of the planned sticks | Render of three planned stick sachets on a linen cloth beside a notebook and pen |
| R7 | Render; drink colour is provisional | Render of a planned nimbu stick and a teaspoon in front of an out-of-focus glass; the drink colour is a placeholder, not the real product |
| R8 | Render of the planned pack | Render of the front of the planned maximus variety carton on a plain warm-grey background |
| R9 | Render of the planned sticks | Render of three planned stick sachets, nimbu, orange and aam panna, each with a level ring filled to a different height |

## T2 check against my own rules (looked at every final at full size)

| Rule | R1/R1v | R2 | R3 | R4 | R5 | R7 | R8 | R9 |
|---|---|---|---|---|---|---|---|---|
| Light: one soft window key ~45 deg, raised 30-40 deg, 5000-5600 K, contact shadow | PASS | PASS (el 45) | hard-sun variant (allowed once) | PASS | PASS | side key az -85 (deliberate, for the glass) | two soft boxes (catalogue cut-out, allowed once) | PASS |
| Angle and lens as specified | PASS 90 mm 15 deg | PASS 50 mm 90 deg | PASS 100 mm | PASS 40 mm | PASS 50 mm | PASS 85 mm f/2 | PASS 100 mm 5 deg | 100 mm 72 deg (trio, not in the draft list) |
| Props: 3 or fewer, real, no other brand, no sport cues | PASS | PASS | PASS | PASS (laptop unbranded) | PASS | PASS | PASS | PASS |
| Condensation only on a cold prepared glass | none shown | none | none | none (room-temperature water) | none | none (no sample) | none | none |
| Liquid colour only from a real sample | n/a | n/a | powder neutral, provisional | water clear | n/a | **FAIL by design: provisional tint, out of focus, held** | n/a | n/a |
| No people or hands | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| One grade across the set | PASS (PBR Neutral, metered) | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| Product legible at 390 px | carton front ~125 px wide in R1v: wordmark and flavour names readable | yes | yes | stick small | yes | stick text upside down to camera | yes | yes |

Known render faults (visible on close inspection): the oak texture has a rippled figure that can read as sand; green (`#7BAE3F`) renders more saturated than the print value because the warm key lowers blue; sticks are slightly stiffer than real foil laminate (no micro-crinkle); R5 cloth looks like paper; R4 water is darker at the base than a real glass would be.

