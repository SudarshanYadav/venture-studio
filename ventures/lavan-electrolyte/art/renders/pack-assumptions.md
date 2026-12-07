# Pack assumptions used in the renders (provisional, to confirm)

Date: 2026-12-07. Owner: Art Director. To confirm: **Brand Strategist** (look, art, label layout) and **Flavour & Product Developer** (sizes, materials, fill).
The renders show a **planned** pack, not a printed one. Every number marked PROVISIONAL is my assumption, not a spec. Change it in `scripts/brand_config.py`, re-run `make_textures.py`, then re-render.

## Taken from existing files (not my assumption)
| Item | Value | Source |
|---|---|---|
| Format | 20 stick sachets per carton, 4 to 6 g per stick | `product/product-spec.md` Part A, section 1 |
| Carton board | Rigid 350 gsm board, tuck-in, sticks stand upright | product-spec.md section 2 |
| Stick film | PET / aluminium foil / PE laminate, **matte outer** (soft-touch lacquer or matte OPP), tear notch both sides | product-spec.md sections 2 and B5 |
| Look | Light paper carton (`#F6F1E7`), level ring + lowercase wordmark, three flavour colour blocks, ring fill level per flavour (nimbu 1/3, orange 2/3, aam panna full) | `brand/round-6/round-6.html`; decision 2026-12-07 light paper + ring |
| Fonts on pack | Bricolage Grotesque (wordmark, flavour names), Instrument Sans (small text), both OFL, extracted from the round-6 file | round-6.html |
| Flavours | nimbu, orange, aam panna | round 6; product-spec B2 |

## My provisional choices (PROVISIONAL, please confirm or replace)
| Item | Value used | Why | Who confirms |
|---|---|---|---|
| Stick flat size | **32 x 108 mm** | Matches the round-6 stick art ratio (90:300) and is typical for a 4 to 6 g stick pack | Product Developer, with the co-packer's film width |
| Stick filled thickness | **3.6 mm** at the centre, pillowed, flat at the seals | About 5 g of agglomerated powder in the usable area | Product Developer |
| End seal length | **9 mm** each end, crimped (vertical serrations) | Common on stick packs | Co-packer |
| Back seal | Centre fin seal, printed over | Common on stick packs | Co-packer |
| Carton outer size | **81 W x 114 H x 46 D mm** | Holds 20 upright sticks in two columns of ten (2 x 32 mm wide, 10 x about 4 mm deep, plus clearance); front ratio matches the round-6 art (300:420) | Product Developer and Brand Strategist (dieline) |
| Carton edge | 0.6 mm rounded fold | Board fold radius | Printer |
| Carton finish | Uncoated-feel matte board with light print varnish (roughness about 0.55) | "Light paper" read; no gloss, foil, emboss or window (none planned or costed) | Brand Strategist, printer proof |
| Tuck flap | Implied by a faint fold line on the top panel only; no flap geometry | Not modelled in detail | Dieline |
| Side panel art | Rotated ring + wordmark, flavour colour band at the foot | I designed it; round 6 shows only the front | **Brand Strategist** |
| Top panel art | Ring + wordmark | I designed it | **Brand Strategist** |
| Back panel | **Left blank** except a small mark | Legal label content (FSSAI logo and number, ingredients, nutrition, net quantity in g, MRP incl. taxes, batch, best before, manufacturer and marketer) is not mine to invent | Brand Strategist + Product Developer |
| Stick back | Flavour colour, fin seal, small mark; batch and best-before area left empty | Same reason | Same |
| Powder colour (R3) | Neutral off-white `#EFEBE2` | No sample exists; product-spec wants pale, natural colours | Replace with a photo of a real sample |
| Prepared drink tint (R7) | Very pale straw (`#F3EFC8`, low density), glass out of focus | **Colour provisional, replace with sample.** No measured liquid colour exists | Product Developer (real dated sample, daylight photo) |

## Departures from the round-6 art (deliberate)
1. The two grey placeholder lines on the carton front ("net quantity [__ g] · price: placeholder, incl. taxes" and "FSSAI logo, licence no., batch, best before: [back panel]") are **left out**. Bracketed placeholders must not appear in anything shown as a page (taste rule T6.7). That area stays empty until real label content exists.
2. "3 flavours · 20 sticks" is set as "3 flavours, 20 sticks" (no middle dot; banned page tell T6.8). The Brand Strategist may restore the original.
3. The veg mark is kept where round 6 placed it (front, bottom right). Whether it stays on the front is the label owner's call.

## Not decided anywhere yet (blocks final renders)
- Dieline, real carton and stick dimensions, film width from the co-packer.
- Back-panel and stick-back legal layout.
- Name: "maximus" is an uncleared placeholder (RED on the name check). The wordmark is one string in `brand_config.py`; a new name means re-running two scripts.
- Final type for the pack (my proposal B1 to test alternatives is unanswered).
