# Pack A render notes (RENDERS of a planned pack, not photographs; INTERNAL CONCEPT)

Date: 2026-12-08 | Art Director | Blender 5.3 (bpy wheel, scratch only, deleted after), Cycles CPU, 128 samples, OIDN denoise, Khronos PBR Neutral, auto-metered on the paper. Same grade as the 2026-12-07 set.

## Pack as modelled (render vs spec)
| Item | Spec source | Modelled | Check |
|---|---|---|---|
| Carton outer | `product/packaging-formats.md` s.00: 81 x 114 x 66 mm | 81.0 x 66.0 x 114.0 mm (asset QA extents, closed) | PASS |
| Count and layout | s.00: 30 sticks, 2 columns of 15 | 30 sticks, 2 x 15, standing, front faces forward (A3) | PASS |
| Board | s.00 BETTER: textured uncoated board, soft-touch | 0.5 mm panels, roughness 0.72, low specular, light sheen, fibre noise bump | Look only; no printer proof |
| Blind-embossed ring | s.00 BETTER | Raised ring in the front bump map (subtle at these distances) | Look only |
| Opening | Layout-matched (see `layout-match.md` M2, M3) | Front tear-away above 50.6% with thumb tab; diagonal side tear; lid hinged on the back, tuck flap on the dieline only | Inferred structure; needs a structural designer |
| Sticks | 32 x 108 mm, 9 mm crimp seals (2026-12-07 assumption, `art/renders/pack-assumptions.md`) | Same mesh as the earlier set, new Pack A art | Provisional size |
| Label | `product/label-draft.md` | Back, right side and stick back carry its dummy text (see `layout-match.md` s.5) | Matches, 5 noted edits |
| Not modelled | | Dust flaps, glue flap, the tuck flap, inner board grain | Hidden in every shot |

## Shot list
| Shot | What | Lens, angle | Light | Props |
|---|---|---|---|---|
| A1 hero | Closed nimbu carton, front + flavour side, 2 sticks | 90 mm, 3/4, 14 deg | Window key from camera-left, 35 deg up, 5200 K, mullion shadow, bounce right | 2 sticks |
| A2 back panel | Back + legal side, frame filled for legibility | 100 mm, near-frontal, 6 deg, focus on the back face, f/16 | Same window key, 30 deg | none |
| A3 open box | Front torn off, lid open 112 deg showing the 30-dot tracker, 30 sticks, insert card | 70 mm, 38 deg, f/8 | Window key 40 deg | insert card, 1 loose stick |
| A4 flavour trio | Nimbu, orange, aam panna cartons, staggered | 85 mm, 3/4, 13 deg | Larger window key | none |
| A5 desk by a window | Orange carton, 1 stick, steel tumbler, notebook on pale oak | 50 mm, 17 deg, f/4.5 | Window key from the left, 30 deg, bounce, room card | 3 (tumbler, notebook, stick) |

No people, no hands, no liquid (no sample exists), no sport cues, no third-party brands. Ground and wall: Poly Haven CC0 plaster and oak (logged in `../image-licence-log.csv`).

## QA
- `qa/qa_pack_a.json` (blender-asset-qa, profile render): closed and open states **pass, 0 errors**. First run failed with three errors, all fixed: the lid underside was coplanar with the wall tops (z-fighting), the tuck flap was a detached part (removed from the mesh, kept on the dieline), and the open lid floated 0.5 mm off the back (hinge moved to the back panel's top inner edge). Warnings left by design: cut-edge rims share one UV point, inner faces reuse the outer UV, panels touch with hidden contact faces.
- Review sheet: not rendered (the skill's sheet script needs a GPU; the QA numbers above and the five finals at 100% are the visual check).
- Every final viewed at 100%. A2 first pass **failed** legibility (focus on the carton centre, 33 mm behind the back face) and was re-rendered with focus on the face; A1 was re-rendered on the QA-fixed mesh. First passes kept in scratch only.

## Known faults (visible on close inspection)
- The emboss and the perforation read faintly at these distances; a macro would show them better.
- The green aam panna colour renders more acid than the print value (same as the 2026-12-07 set).
- Sticks inside the carton are evenly spaced and very straight; real sticks lean and settle.
- The plaster ground reads mid-grey, not near-white.
- Tracker numbers start at the top and run clockwise; whether day 1 should sit at the top is a Brand Strategist call.
