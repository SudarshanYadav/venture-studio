# Lavan (working name "maximus"): brand home page concept

Local, static, high-fidelity mock of the brand home page. **Not for deployment.** Nothing is sold, no data is collected, buttons show a "concept mock" note and do nothing. Status: **DRAFT** (see the quality-bar score in the Developer report).

## Open it
Open `index.html` in any browser. It is one self-contained file (about 165 KB, fonts embedded, works offline, no external requests, no trackers).
Rebuild after edits: `python3 src/build.py` (reads the OFL fonts from `../brand/round-6/round-6.html`).

## Concept toggle (top strip, dev only)
- Carton and page: light paper (default) or dark ink.
- Logo: ring and word (default) or word only.

## Brand system used
`../brand/round-6/round-6.html`: palette (paper #F6F1E7, ink #14201B, nimbu #F2D22E, orange #EE6A1F, aam panna #7BAE3F), Bricolage Grotesque and Instrument Sans (OFL), level-ring mark, carton and stick drawn as original SVG. No photos, no third-party images.

## Placeholders the founder must fill (all shown in square brackets on the page)
| Where | Placeholder | Owner |
|---|---|---|
| Hero, footer, cartons | Price, "[founder's call]", incl. all taxes | Founder |
| FAQ "Do I pay today" | Waitlist (no payment) or refundable pre-order payment | Founder |
| FAQ "Do I pay today" | Refund timeline "[x] days" | Founder |
| FAQ "When will it ship" | Ship date "[founder]" | Founder |
| FAQ "Where do you deliver" | Delivery areas, courier, delivery time, delivery charge | Founder |
| What is inside | Per stick weight "[4 to 6 g]" | Maker / formulation |
| What is inside | Sodium, potassium, magnesium, chloride "[mg]", total sugars "[g]" | Maker / lab report |
| What is inside | Ingredient list; full FSSAI nutrition table | Maker, checked by food-law professional |
| Carton art | Net quantity "[__ g]"; FSSAI logo, licence no., batch, best before (back panel) | Maker / FSSAI route |
| Footer | Legal entity name, registered address | Founder |
| Footer | FSSAI licence no. (pending, none yet) | Founder, after licence |
| Footer | Grievance officer name, email, phone and hours | Founder |
| Footer | Terms of sale, refund and shipping policy, privacy policy (text and links) | Founder, with lawyer |
| Proof | Real reviews, none shown until they exist | Earned after first batch |
| Name | "maximus" is a working name, trademark check not done (name-check RED) | Founder, attorney |

## Decisions and checks this page depends on (not made yet)
- "Numbers on the front of the box" is shown as an **aim**: the founder has not answered the honesty-gate question, and the maker and final label must allow it.
- "Dissolves in about 30 seconds" and "matte soft-touch stick" are **targets from `../product/product-spec.md`**, labelled on the page as not measured; no sample exists.
- Flavour lines are flavour briefs only; taste notes wait for the taste panel.
- "electrolyte mix" is used as a category descriptor on the carton (as in round 6). Have the food-law professional confirm the permitted descriptor before print or ads.
- The salt caution in the FAQ ("ask your doctor if on a salt-restricted diet") is a safety line, wording to be confirmed by the same professional.
- Vote buttons for the fourth flavour record nothing.

## Screenshots (`screenshots/`)
`desktop-full-1366.png`, `desktop-top-1366.png`, `phone-full-390.png`, `phone-top-390.png` (deviceScaleFactor 1), `desktop-top-1366@2x.png` (for the founder), plus `variant-dark-ring-desktop-full.png` and `variant-dark-wordonly-phone-top.png` for the toggle.
