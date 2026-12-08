# 2026-12-08: Lavan packaging comes before more pack imagery; founder sets format and working price

**Decision:** Lavan focus moves to the physical pack before more imagery. The founder set three inputs: a **30-stick monthly pack**, a **working price of ₹70 per serving** (about ₹2,100 per box incl. taxes), and **FSSAI-style label rules taken approximately from public sources** so that mock-ups look real (dummy values, internal concept only). The page rebuild (ORG step 4) is **paused** until the pack is settled.

**Approved by:** Founder, 2026-12-08. Relayed by the CEO and recorded by the Chief of Staff. Founder's words on sequencing: "If we have a good idea of packaging we will be able to create better images."

**Context:**
- Pack imagery and renders came before the pack itself was specified. The Brand Strategist's teardown (commit `a8dad5d`) and the Flavour & Product Developer's packaging formats (commit `21e6636`) now give the pack a shape, a cost range and a label draft.
- Earlier formats were costed on a 20-stick basis at the superseded ₹599 price. The Flavour & Product Developer's 20-stick recommendation (test with 20 first) is **superseded** by the founder's 30-stick choice.
- Price and positioning remain the founder's (decision 2026-12-03: [lavan-launch-prep](2026-12-03-lavan-launch-prep.md)). No agent sets or recommends the price.

**Numbers (copied from the source deliverables; not recomputed):**
- Price: ₹70 per serving x 30 = ₹2,100 per box incl. taxes (founder; [packaging-formats.md §00](../ventures/lavan-electrolyte/product/packaging-formats.md)).
- Packaging total (carton plus sticks, at 1,000 units, E, Low confidence), as a share of ₹2,100 ([packaging-formats.md §00](../ventures/lavan-electrolyte/product/packaging-formats.md)):

| Tier | Share of ₹2,100 (low to high, mid) | Note |
|---|---|---|
| GOOD: tuck-end, 350 gsm, matte lam | 2.1 to 4.5%, mid 3.3% | Baseline |
| BETTER: textured board, soft-touch, blind-embossed ring | 3.2 to 6.4%, mid 4.8% | Recommended minimum in the deliverable |
| PREMIUM: rigid drawer and insert | 5.3 to 11.3%, mid 8.3% | Quote as an option |

- Outer courier shipper: 0.5 to 1.2% of ₹2,100 (E). GST rate, powder, flavour, co-packer margin and shipping are **not** in these figures.
- Relative cost of the three concepts (Brand Strategist, [teardown.md §4](../ventures/lavan-electrolyte/brand/packaging/teardown.md)): **A** Quiet Ledger matches BETTER (about 3 to 6%); **B** Matchbox Drawer matches PREMIUM rigid (about 5 to 11%); **C** Counter Caddy + Refill is **not costed**. Its caddy-first order is a hypothesis, the refill carton is near GOOD or BETTER.
- Price comparison: Fast&Up Reload about ₹12 per tablet ([product-spec.md](../ventures/lavan-electrolyte/product/product-spec.md)) or ₹13 per serving ([research REPORT.md](../ventures/lavan-electrolyte/research/REPORT.md)). ₹70 is about 5 to 6 times that.
- Research price band: "clean-label daily at ₹35 to 45 per serving with a subscription" ([research REPORT.md](../ventures/lavan-electrolyte/research/REPORT.md), PARK until Stage 2). ₹70 is about 1.6 times the top of that band and 2 times the bottom.

**Choice and why:**
- Pack first. The founder's reasoning is that a settled pack gives better images. The Flavour & Product Developer agrees that format drives unit cost, MOQ and shelf life, and that the Brand Strategist cannot choose a finish the printer cannot build.
- Use the BETTER tier as the first-run minimum (digital proof first, then offset once the label text is frozen). Quote PREMIUM rigid alongside. Decide after quotes and a rigid hand sample exist.
- Label draft ([label-draft.md](../ventures/lavan-electrolyte/product/label-draft.md), commit `21e6636`) is for internal mock-ups only. Its identifiers are dummies (licence numbers, batch, dates, address, barcode, brand). It is not for print, listings or review by a food-law professional.
- FSSAI rules in the label draft are taken from the FSSAI Labelling and Display Regulations 2020 compendium, Version-II (29.12.2021), opened 2026-12-08 ([fssai-route.md](../ventures/lavan-electrolyte/product/fssai-route.md) for the route). Post-2021 amendments were not checked. A food-law professional must confirm before any print or sale.
- No health or performance wording on the pack. "ORS" is not used (CLAUDE.md §7). Nutrient rows are ingredient facts only.

**Pushback (passed to the founder; the founder decides):**
- **Flavour & Product Developer:** ₹70 per serving is about 5 to 6 times Fast&Up, so the pack must justify the price in the hand. Test willingness to pay before buying inventory.
- **Brand Strategist:** at ₹2,100 the pack must also carry trust (disclosure, batch report QR, honest pre-order terms). Premium touch and interior design move from nice-to-have to required.
- **CEO view (Chief of Staff agrees with the test-before-inventory point):** this matches the studio's standing rule to validate CAC with smoke tests before inventory ([decision 2026-11-25](2026-11-25-validate-cac-before-inventory.md)). No willingness-to-pay test is scheduled or approved yet. The ₹35 to 45 research band is itself Low confidence (7 to 11 Nykaa ratings per product). The price gap is therefore unresolved, not settled. Founder decides.

**Open risks:**
- **Price gap:** ₹70 is above the research band. Willingness to pay is untested. Pre-orders at ₹2,100 need an honest ship date and refund terms (refund on request before shipping, automatic refund if late, CLAUDE.md §7). Not a packaging matter, but flagged.
- **Packaging costs are estimates (E, Low).** No Indian printer, film or co-packer quote exists. Stick-film MOQ and co-packer film width are unknown. The carton dieline should lock only after the co-packer confirms the stick.
- **Label legal reading:** "surface area" in Reg 8(1) (one face or both) and the Legal Metrology format are **Unknown** in our sources. Brand-owner licence display is open.
- **Shelf life:** a 30-stick monthly box needs a 12-month shelf-life evidence base. None exists for this powder.
- **Dummy values in renders:** a render with a placeholder licence number could be mistaken for a real pack. Renders must stay internal until real values are set.
- **Pack-first sequencing** delays the page rebuild and any real-pack photography until quotes and a sample exist.

**Approved / not approved:**
- Approved (founder, 2026-12-08): 30-stick monthly pack; working price ₹70 per serving (positioning only); internal mock-up labels from public FSSAI rules, dummy values; step 4 paused.
- Not approved: any spend (printed mock-up, reference packs, quotes, professional fees); any supplier or printer contact; any public page, ad or print run; any price change by agents; any push.

**Links:** [packaging-formats.md](../ventures/lavan-electrolyte/product/packaging-formats.md) · [label-draft.md](../ventures/lavan-electrolyte/product/label-draft.md) · [teardown.md](../ventures/lavan-electrolyte/brand/packaging/teardown.md) · [references.md](../ventures/lavan-electrolyte/brand/packaging/references.md) · [references.html](../ventures/lavan-electrolyte/brand/packaging/references.html) · [pack-A Humantra-structure decision](2026-12-08-lavan-pack-a-humantra-layout.md) · [AI imagery for internal concepts](2026-12-07-ai-imagery-for-internal-concepts.md) · [home page plan](2026-12-07-lavan-home-page-top-of-class-plan.md) · [launch prep](2026-12-03-lavan-launch-prep.md)
