# Home-page proposal renders (RENDERS of the planned pack A, not photographs; INTERNAL CONCEPT)
Date 2026-12-08 | Art Director | Blender 5.3 (bpy wheel in scratch, deleted after), Cycles CPU 4 cores, 96 spp adaptive, OIDN, Khronos PBR Neutral, exposure auto-metered on the paper (same grade as the pack A set).
Scene: `scripts/hp_scene.py`, which imports `art/pack-a/scripts/pack_a_scene.py` unchanged (carton A geometry, 30 sticks, light helpers). Print textures regenerated with `pack_a_art.py` from `brand_config.py` (no art changes).

| Shot | File | Size | Lens, angle | Light | Props | Use |
|---|---|---|---|---|---|---|
| H1 | `png/H1_hero-open-box-16x9_render.png` | 2560x1440 | 85 mm, 3/4, 15 deg, f/8; aimed left of the products so the left 40% stays calm for the headline | Window key camera-left (az -62, el 32), 5200 K, mullion bars, bounce right, room card | open nimbu carton (lid 112 deg, 30 sticks), closed orange carton, 2 loose sticks, steel tumbler | Desktop hero |
| H1m | `png/H1m_hero-open-box-4x5_render.png` | 1600x2000 | 70 mm, 18 deg, f/8, vertical shift 0.21 for wall headroom | same | same | Mobile hero |
| H2 | `png/H2_flavour-sticks-flatlay-1x1_render.png` | 2000x2000 | 50 mm, top down (89.5 deg), f/11 | Soft key az -45, el 42, bounce | three sticks only | Flavours section; comp B hero |

Render vs spec: carton 81 x 114 x 66 mm and 30 sticks in 2 x 15 (`product/packaging-formats.md` s.00) via the pack A build; sticks 32 x 108 mm (provisional). Tear-off front and hinged lid are a **concept** (no dieline yet). No liquid, no powder colour, no people, no hands, no sport cues, no third-party brands.
Asset QA: geometry is the pack A carton and stick builders unchanged; `art/pack-a/qa/qa_pack_a.json` (blender-asset-qa, closed and open) passed with 0 errors. The new scenes only place those objects; no new meshes except ground, wall and the tumbler from `lavan_scene.py` (used in the QA-reviewed 2026-12-07 set). Every final viewed at 100%.
Known faults: oak ripple can read as sand; aam panna green renders more acid than print; loose sticks overlap slightly in H1/H1m; the lid's "mark one each day" line is tiny and illegible at page sizes (fine, it is real pack art). H1 and H1m put the open carton's front label in shadow less than A3 does, so "maximus" and "nimbu" read at 390 wide.
Previews (24 spp, 25%) were used to frame; two framings were rejected (H1 too tight and centred; H1m without headroom, headline sat on the lid).
