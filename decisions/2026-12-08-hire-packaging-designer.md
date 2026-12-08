# 2026-12-08: Hire a Packaging Designer agent (sonnet) for production documents

**Decision:** The studio adds a **Packaging Designer** agent (`.claude/agents/packaging-designer.md`, model sonnet). It turns signed-off pack art into production documents: dieline, finishes spec, print spec sheet, printer questions list and a label-fit check. It drafts only and never contacts a printer.

**Approved by:** CEO, 2026-12-08 (recruiter draft and skill vetting). Founder spend is not involved: the agent costs nothing to run beyond the usual token budget. Any printer, quote, sample or print run needs a separate founder OK ([ORG.md](../ORG.md) 16c).

**Context:**
- The pack art and renders exist (pack A, [decision](2026-12-08-lavan-pack-a-humantra-layout.md)), but nothing a printer could quote or proof from does: no dieline, finishes map, print spec or label-fit check.
- The founder asked for an AI agent for this role, not research on human designers ([ORG.md](../ORG.md) feedback note).
- The pack-first decision ([decision](2026-12-08-lavan-packaging-first.md)) makes production documents the next step before any printed mock-up.

**Choice and why:**
- A separate agent, not the Art Director: the Art Director owns taste and sign-off; the Packaging Designer owns structure and print readiness.
- Skills, both vetted in [SOURCES.md](../.claude/skills/SOURCES.md):
  - `alterlab-vcd-packaging` (MIT): structure, dieline and spec templates. Its FDA/EU label examples do not apply (FSSAI via `label-draft.md`). Its "always specify Pantone" advice is overridden by one-ink concepts.
  - `packaging-print-production` (Apache-2.0): file prep, PDF/X settings and preflight. Written for tabletop games; ignore card, punchboard and token parts.
- Test dieline already made for the 30-stick carton (81 x 114 x 66 mm), commit `0058996`, at `ventures/lavan-electrolyte/brand/packaging/dieline-test/`.

**Numbers:** none new. Carton size comes from [packaging-formats.md §00](../ventures/lavan-electrolyte/product/packaging-formats.md) and is not re-checked here.

**Open risks:**
- Printer tooling figures (board, caliper, bleed on the actual press) are not confirmed until a printer answers. The agent marks them "to confirm".
- Label legal text is only as good as `label-draft.md`, which a food-law professional must check before print.
- The skills' persona text ("memory", "autonomous") is not a capability. Treat as style guidance.

**Approved / not approved:**
- Approved (CEO, 2026-12-08): the agent definition and the two skills.
- Not approved: applying pack A to the dieline (waits on founder answers, ORG Next steps 18); any printer or quote contact; any print or sample spend.

**Links:** [agent file](../.claude/agents/packaging-designer.md) · [SOURCES.md](../.claude/skills/SOURCES.md) · [ORG.md](../ORG.md) · [packaging-first decision](2026-12-08-lavan-packaging-first.md)
