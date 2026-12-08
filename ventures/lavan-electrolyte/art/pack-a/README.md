# Pack A "Quiet Ledger", layout-matched (INTERNAL CONCEPT, DRAFT, 2026-12-08)
Concept A from `brand/packaging/teardown.md`, laid out like the observed Humantra carton front and filled with our identity.
Start with `contact-sheet.png`, then `layout-match.md`.

| Path | What |
|---|---|
| `png/`, `web/`, `contact-sheet.png` | Renders A1 to A5 (masters with a burned-in "Render" caption; WebP 1600 px for pages) |
| `flats/sheets/` | Per flavour: all flats on one sheet (`a_flats_*.png`) and a dieline sketch (`a_dieline_*.png`) |
| `flats/nimbu-print-res/` | Nimbu faces at 20 px/mm (sticks 30 px/mm) + emboss/perforation and stick height maps |
| `layout-match.md` | Matched vs ours, observed vs inferred, distance verdict, label check |
| `render-notes.md` | Shot list, lens, light, materials, QA, known faults |
| `qa/qa_pack_a.json` | blender-asset-qa result for the carton (closed and open) |
| `internal-distance/` | INTERNAL ONLY: Humantra crop and side-by-side sheets |
| `scripts/` | `pack_a_art.py` (flats), `pack_a_scene.py` (renders), `qa_pack_a.py`, `post.py` |

Swap name, colours, sizes or label text in `art/renders/scripts/brand_config.py` (PACK_A, FLAVOUR_FOOD_NAME, INGREDIENTS,
NUTRITION, LABEL), then: `python -I scripts/pack_a_art.py <fonts> <tex>`; `python -I scripts/pack_a_scene.py --shot A1 --preset final --out A1.png --tex <tex> --assets <polyhaven>` (bpy 5.3, CPU); `python -I scripts/post.py <renders> . <fonts>`.
Fonts: Bricolage Grotesque and Instrument Sans (OFL), extracted from `brand/round-6/round-6.html`. Poly Haven CC0 textures as logged in `../image-licence-log.csv`.
Renders do not pass quality bar W2, W11, W12, B11, B12 or A2 and never run as ads.
