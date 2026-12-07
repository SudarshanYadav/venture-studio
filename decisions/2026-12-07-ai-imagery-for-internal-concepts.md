# 2026-12-07: AI-generated imagery allowed for internal concept work

**Decision:** For internal and private concept work (look-and-feel pages, mock-ups, benchmark boards), AI-generated people, scenes and drink colour are allowed, chosen for visual quality. Concept work shows the feel of the brand. It is not a public or ad asset. The public and ads gate is unchanged and applies at launch.

**Approved by:** Founder, 2026-12-07. Relayed by the CEO and recorded by the Chief of Staff.

Founder, verbatim:
- "Honestly, you can use AI people, you can use AI drink color, whatever makes it look good. We are just trying to get a feel of things, so we can always change these things later. So this is a page we should clearly give the feel of what this would look like."
- Earlier the same day: "AI has gotten really, really good in terms of creating videos, creatives. So it's difficult to believe that we cannot create really good looking images with AI tools. Research deeper and figure out a solution."

**Context:**
- Art Director step 1, benchmark (commit `2abf7d3`, [benchmark.md](../ventures/lavan-electrolyte/brand/benchmark/benchmark.md)): our current page scores 22 of 50 against a benchmark median of 30 and a top score of 40 (Graza). Imagery is our largest gap (−3 against the median). Photo coverage of the first three viewports is 0% on desktop and mobile; the benchmark range is 22% to 73%.
- Art Director steps 2 and 3 (commit `430b44d`): 9 renders of the planned pack, each labelled "Render" (R7 on hold), 8 licensed Unsplash mood images, and a licence log of 41 rows ([image-licence-log.csv](../ventures/lavan-electrolyte/art/image-licence-log.csv)). Renders are pre-launch working imagery. They do not pass quality bar items W2, W11, W12, B11, B12 or A2.
- The quality bar ([playbooks/quality-bar.md](../playbooks/quality-bar.md), AI-assisted imagery row) allowed AI only for "backgrounds, textures and mood", never for the product, a result or people presented as customers. Applied to concept pages, this produced drafts that cannot show the feel of the brand. The founder's view is that concept pages should show it.

**Choice and why:**
- Internal and private concept work may use AI-generated people, scenes and drink colour, chosen for visual quality. Reason: the founder wants to see what the brand would look like, and any element can be changed later.
- Internal concept images are labelled internally as AI-generated, so they cannot be mistaken for real photographs.
- **Gate before anything is public or in ads** (CLAUDE.md §7 is unchanged). All of these must hold:
  1. AI people are not shown as customers, users or testimonials.
  2. Drink colour matches a real, photographed sample of the product.
  3. AI-content labels apply under Meta advertising policy, ASCI guidance and Indian consumer rules. The Chief of Staff has not verified the exact label wording; see open risks.
  4. The quality bar's public rules stay as written. Its AI-imagery row is not edited beyond a pointer to this decision.
- **Supersedes, for internal concept work only:** the quality-bar line "Allowed **only** for backgrounds, textures and mood." Past decisions are not rewritten.

**Numbers:** No spend. The quality-bar row shows an AI tool at ₹0–2k a month. That figure is a playbook estimate, not a quote, and no tool is approved here. Any paid AI tool needs a founder OK (CLAUDE.md §8).

**Open risks:**
- Gate leak: concept pages could be shared, pasted into the live site or used in an ad. Mitigation: internal labels, and the public gate above applies before any launch.
- Colour and product accuracy: AI drink colour can drift from the real product. The gate requires a match to a real sample before public use.
- Platform and legal rules for AI-generated people and AI labelling in India and on Meta are not yet researched in full. The Art Director's tool research (`ventures/lavan-electrolyte/art/ai-imagery/research.md`, in progress) covers tools and licence terms; labelling rules need a separate check before any public use.
- AI imagery does not satisfy the quality-bar photo items (W2, W11, W12, B11, B12, A2). Those still need real photographs of the real product.
- Tool licence and training-data terms are unverified until the research is reviewed.

**Approved / not approved:**
- Approved: AI people, scenes and drink colour in internal concept work.
- Not approved: any public page, ad or post using AI imagery; any paid AI tool subscription; any change to the public quality-bar rules.

**Links:** [Feedback loop](../ORG.md) (lessons in `.claude/agents/art-director.md` and `.claude/agents/brand-strategist.md`); [quality bar note](../playbooks/quality-bar.md); [Lavan home page plan](2026-12-07-lavan-home-page-top-of-class-plan.md).
