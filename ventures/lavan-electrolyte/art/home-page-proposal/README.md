# Lavan home page: design proposal (INTERNAL CONCEPT, DRAFT, 2026-12-08)
For the founder's yes or redirect **before any code**. Open `proposal.html` in a browser (it loads files from this folder and from `../stock/web/`).
Every product image is a **Render** of the planned pack A, not a photograph. Price is the founder's working price. Label values are dummies. Name "maximus" is an uncleared placeholder.

| Path | What |
|---|---|
| `proposal.html` | The proposal: two directions, the full page section by section, type, buttons, colour, benchmark target, five founder questions. Built by `scripts/build_proposal.py` + `scripts/proposal.css` |
| `comps/` | High-fidelity comps (PNG, 2x): `comp-{a,b}_{hero,mid}_{desktop,mobile}.png`; HTML sources in `comps/src/`; `comp-checks.json` (image share, fold, sizes, fonts), `contrast.json` |
| `page-spec-draft.md` | What the Developer builds once approved. DRAFT |
| `renders/` | New renders H1, H1m, H2 (`png/` masters, `web/` WebP), `scripts/hp_scene.py`, `scripts/export_web.py`, `render-notes.md` |
| `img/` | Pack A web renders with the burned-in caption cropped off (stopgap; captions are HTML) |
| `fonts/` | Bricolage Grotesque, Instrument Sans, Instrument Serif (SIL OFL 1.1, Google Fonts WOFF2 subsets, downloaded 2026-12-08) |
| `screens/` | Playwright screenshots of `proposal.html` at 1366x768 and 390x844 (top and full) + `proposal-checks.json` |

Re-run: `NODE_PATH=/opt/node22/lib/node_modules node scripts/shoot_comps.js`, `node scripts/shoot_proposal.js`, `node scripts/contrast_hero.js && python3 -I scripts/contrast_hero.py`, `python3 -I scripts/build_proposal.py`.
Renders: bpy 5.3 wheel in scratch (CPU), textures from `pack-a/scripts/pack_a_art.py`, Poly Haven CC0 oak, plaster and blinds HDRI in scratch (logged in `../image-licence-log.csv`).
Renders do not pass quality bar W2, W11, W12, B11, B12 or A2 and never run as ads. Nothing here is published, built or shared.
