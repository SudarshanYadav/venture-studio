# ORG: venture-studio org chart and status

Last updated: 2026-12-07 by chief-of-staff (Art Director steps 1 to 3 DONE and reviewed; AI imagery allowed for internal concepts, decision and lessons recorded; AI imagery tools research IN PROGRESS; path conflict resolved; Lavan round 6 Q3 still open; git: 30 commits unpushed, nothing pushed; Mrudu NO-GO on the shower-cartridge form still pending founder confirmation).

**Rule: two-way street.** Every specialist challenges the brief and flags what the studio is missing; every report ends with "What I'd do differently / what we're missing"; the CEO passes material pushback to the founder with its own view alongside. See `CLAUDE.md` §5 and [decision](decisions/2026-11-25-two-way-street.md).

```
Founder (board: approves money, launches, publishing, contacts, GitHub pushes)
└── CEO: Chanakya (main Claude Code session: staffs, briefs, reviews, reports; does not do the work)
    ├── Chief of Staff   (.claude/agents/chief-of-staff.md)
    ├── Recruiter        (.claude/agents/recruiter.md)
    ├── Developer        (.claude/agents/developer.md)
    ├── Marketing Lead   (.claude/agents/marketing-lead.md)
    ├── Finance Analyst  (.claude/agents/finance-analyst.md)
    ├── Market Researcher (.claude/agents/market-researcher.md)
    ├── Flavour & Product Developer (.claude/agents/flavour-product-developer.md)
    ├── Brand Strategist (.claude/agents/brand-strategist.md)
    └── Art Director     (.claude/agents/art-director.md)
```

## Roles

| Role | Remit | Skills / playbooks | Model |
|---|---|---|---|
| Chief of Staff | Keeps ORG.md, `decisions/`, venture folders and indexes current; onboards new agents; packages the org (git, zip). | `playbooks/smoke-test.md` | haiku |
| Recruiter | Finds existing expert skills/agents/plugins (catalogs, web, public repos); vets for safety + licence; installs into `.claude/skills/` with provenance in `SOURCES.md`; drafts new agent definitions. | `.claude/skills/SOURCES.md` | sonnet |
| Developer | Landing pages, refundable pre-order checkout (Razorpay), Meta Pixel + CAPI, deploys; verifies with Playwright. Builds the Art Director's page spec; does not set visual taste. | frontend-design, cro, copywriting, conversion-tracking, offers, web-design-guidelines (build QA), review-animations (motion check) | sonnet |
| Marketing Lead | Meta ad test plans, creatives, offline tests, tracking sheets, ad compliance. | ads, ad-creative, ab-testing, customer-research, marketing-psychology, offers, launch; `playbooks/smoke-test.md` | sonnet |
| Finance Analyst | Unit economics, max CAC / CPO go-no-go, payback, pricing, sensitivity; builds calculators. | ads/references/payback-period.md, pricing, ab-testing/references/sample-size-guide.md; `playbooks/smoke-test.md` | sonnet |
| Market Researcher | Deep market research for India only (market potential, competition, launch plan, growth potential) before any landing page, ads or spend. | `playbooks/market-research.md`; `competitor-profiling`, `market-sizing` | sonnet |
| Flavour & Product Developer | Flavour research for India, formulation brief, desk co-packer shortlist, FSSAI route and labelling, taste-panel protocol, premium product feel. Does not set price. | customer-research, competitor-profiling, offers; `playbooks/quality-bar.md`. No food-science skill vetted (see `SOURCES.md`); uses primary sources. | sonnet |
| Brand Strategist | Audience, positioning, naming with trademark-check step, identity, packaging direction. Runs fast founder-feedback rounds of 2–3 directions each, logged in `ventures/lavan-electrolyte/brand/feedback-log.md`. | product-marketing (MIT, vetted), customer-research, competitor-profiling, frontend-design, copywriting, ad-creative, marketing-psychology; `playbooks/quality-bar.md` | sonnet |
| Art Director | Taste and visual sign-off for brand home pages, landing pages, renders and imagery: benchmark against top DTC brands on a scored rubric, direct and make photoreal renders of our own pack (labelled "Render"), pick licensed mood stock with a licence log, write the page spec, sign off or send back the build. Not brand strategy (Brand Strategist), code (Developer) or ad plans (Marketing Lead). | art-direction, web-design-guidelines, review-animations, blender-core, blender-rendering, blender-lighting-lookdev, blender-pbr-materials, blender-asset-qa; frontend-design, cro, copywriting; `playbooks/quality-bar.md` | opus |

## Current assignments

| Role | Assignment | Status | Output |
|---|---|---|---|
| Finance Analyst | Unit economics + go/no-go calculator for Mrudu and Lavan | **DONE** (reviewed by CEO) | `ventures/mrudu-shower-softener/finance/unit-economics.md`, `.../calculator.html`; published privately at https://claude.ai/artifact/CynyzBu2qb1XW1uxzsDFQ6 |
| Finance Analyst | Mrudu GST-inclusive, prepaid-only scenario | **DONE** (reviewed by CEO) | Section 0 of `ventures/mrudu-shower-softener/finance/unit-economics.md`. Bars: max CAC ₹730, GO ₹511, trusted GO ₹475, trusted KILL ₹1,096. [Decision](decisions/2026-11-25-mrudu-launch-bars-gst-prepaid.md) |
| Developer | Mrudu refundable pre-order landing page | **DRAFT: fails quality bar (see quality-audit.md)**: 6 of 21 checks pass. Not deployed, no keys. Checkout + Pixel logic tested with stubs; server code never run (Node not installed). | `ventures/mrudu-shower-softener/landing/` (`index.html`, `policies.html`, `server/`, `api/`, `README.md`, `screenshots/`) |
| Developer | Lavan landing page | **DRAFT: local concept mock only** (placeholders, not deployed, not for deployment). Recorded here as NOT STARTED until 2026-12-07, which was stale. To be rebuilt under the Art Director's plan (step 4). | `ventures/lavan-electrolyte/landing/` (`index.html`, `README.md`, `src/`, `screenshots/`) |
| Marketing Lead | Mrudu Meta test plan | **DRAFT: fails quality bar (see quality-audit.md)**: ads 6 of 14 checks pass. Verdict: do not launch until cartridge capacity is measured. | `ventures/mrudu-shower-softener/marketing/` (`test-plan.md`, `creatives.md`, `tracking.csv`, `offline-test.md`) |
| Marketing Lead | Mrudu brand kit | **DRAFT: fails quality bar (see quality-audit.md)**: 4 of 15 checks pass. Note: Developer has not yet applied the brand hand-off to the landing page (waiting until the capacity blocker is resolved); no stock images downloaded. | `ventures/mrudu-shower-softener/marketing/brand/` (`brand-kit.md`, `wordmark.svg`, `icon.svg`, `product-render.svg`, `ad-mockups.html`, `images.md`, `handoff-to-developer.md`) |
| Marketing Lead | Global-standard creative quality bar + audit | **DONE** (reviewed by CEO) | `playbooks/quality-bar.md`, `ventures/mrudu-shower-softener/marketing/quality-audit.md`. [Decision](decisions/2026-11-26-global-quality-bar.md) |
| Recruiter | Initial skill sourcing (12 marketing/design skills) | **DONE** (vetted by CEO) | `.claude/skills/`, `.claude/skills/SOURCES.md` |
| Chief of Staff | Set up persistent org pack + local git repo | **DONE** | This repository |
| Chief of Staff | Two-way-street rule | **DONE** | [Decision](decisions/2026-11-25-two-way-street.md) |
| Finance Analyst | Mrudu cartridge-capacity desk research | **STOPPED by founder 2026-11-26, then dropped for now**; no partial output | None. |
| Chief of Staff | Migration package for the founder's personal account | **DONE**: transferred and pushed to private GitHub repo SudarshanYadav/venture-studio on 2026-11-26 | `export/venture-studio-2026-11-26.zip`, [MIGRATION.md](MIGRATION.md), [founder-preferences.md](founder-preferences.md). [Decision](decisions/2026-11-26-migrate-to-personal-account.md) |
| Recruiter | Market-research agent + playbook | **DONE (reviewed by CEO)** | `playbooks/market-research.md`, `.claude/agents/market-researcher.md`, skills `competitor-profiling` and `market-sizing`. |
| Chief of Staff | Model allocation + new rules | **DONE** | `.claude/agents/*.md` (model lines), [CLAUDE.md](CLAUDE.md) §9 and §12. [Decision](decisions/2026-11-26-market-research-and-model-budget.md) |
| Market Researcher | Mrudu Stage 1 market screen (India + UAE) + candidate segments | **DONE (reviewed by CEO)**. Result: **NO-GO on the shower-cartridge form**: resin capacity of about 12–166 L at Bengaluru hardness, flow 26–150× over the resin's rating, and competitors only "condition". | `ventures/mrudu-shower-softener/research/` (`archive/market-research.md`, `archive/competitors.md`, `customer-voice.md`, `bench-test-spec.md`, `sources.md`; first two superseded by REPORT.md) |
| Market Researcher | India hard-water landscape: players, prices, customer problems, channels | **DONE (reviewed by CEO)** | `ventures/mrudu-shower-softener/research/REPORT.md` (superseded drafts in `archive/`) |
| Market Researcher | Consolidated Mrudu research into one REPORT.md; single-report template made standard | **DONE (reviewed by CEO)** | `ventures/mrudu-shower-softener/research/REPORT.md` |
| Chief of Staff | Feedback loop: lessons sections in every agent + CLAUDE.md §13 | **DONE** (founder approved 2026-11-27) | `CLAUDE.md` §3 and §13, `.claude/agents/*.md` ("Lessons from the founder"), `playbooks/market-research.md` (Link column). [Decision](decisions/2026-11-27-feedback-loop.md) |
| Market Researcher | WaterScience CLEO tap deep dive, cost to make, demand by city | **IN PROGRESS** | `ventures/mrudu-shower-softener/research/REPORT.md` §16 (not yet written) |
| Market Researcher | Lavan electrolyte: Stage 0 (decode inspiration brand Humantra) + Stage 1 (India market map) + feedback on proposed 5-stage research structure | **DONE (reviewed by CEO)**. Stage 0: CONTINUE. Stage 1: CONTINUE to a narrow Stage 2, low confidence; ₹599/20 fails the CAC bar (max CAC about ₹289 GST-incl.), works only at about ₹699–899. Known gaps: no Indian customer quotes; Amazon.in, Blinkit and Zepto, and Meta Ad Library were blocked; costs are placeholders. | `ventures/lavan-electrolyte/research/` (`REPORT.md`, `structure-feedback.md`, `customer-voice.md`, `sources.md`, `calc/`) |
| Recruiter | Hire Flavour & Product Developer + Brand Strategist; source skills | **DONE (reviewed by CEO)** | Both agent files (`.claude/agents/flavour-product-developer.md`, `.claude/agents/brand-strategist.md`), `.claude/skills/product-marketing/` (MIT, vetted), `.claude/skills/SOURCES.md` |
| Flavour & Product Developer | Lavan flavour research, product spec, co-packer shortlist, FSSAI route, taste-panel protocol | **DONE (reviewed by CEO)**. Launch set: Nimbu, Orange, Aam panna, plus 1 gated (Jaljeera or tender coconut). FSSAI timing is unknown and may push first shipment to about week 14–18 (CEO estimate; the FSSAI file says "later than week 10", not yet 14–18). | `ventures/lavan-electrolyte/product/` (`flavour-research.md`, `product-spec.md`, `copacker-shortlist.md`, `fssai-route.md`, `taste-panel-protocol.md` + `taste-panel-results-template.csv`, `sources.md`). Not yet present from the agent's output list: `formulation-brief.md`, `fssai-and-labelling.md`, `premium-feel-spec.md` (`product-spec.md` and `fssai-route.md` cover part of this; CEO to decide if they are still needed). |
| Brand Strategist | Lavan brand: rounds 1 to 6 (audience, name, colour, pack, look) | **IN PROGRESS.** Round 6 answered 2026-12-07: light paper carton; logo = level ring with wordmark. Q3 (approve the look to polish and take to name and trademark steps) **open**; CEO treats round 6 as the working direction. Name is a placeholder (Maximus, RED to lock). Still DRAFT against the quality bar; no trademark, domain, real-people or reading tests run. | `ventures/lavan-electrolyte/brand/` (`round-1/` to `round-6/`, `feedback-log.md`, `name-check-maximus.md`). Decisions: [round 6](decisions/2026-12-07-lavan-round6-light-paper-ring.md) |
| Recruiter | Hire Art Director + design and render skills | **DONE (reviewed by CEO)**. Art Director onboarded (opus). Skills approved 2026-12-07: art-direction, web-design-guidelines, review-animations, blender-core, blender-rendering, blender-lighting-lookdev, blender-pbr-materials, blender-asset-qa. Pending Developer use: web-design-guidelines and review-animations. | `.claude/agents/art-director.md`, `.claude/skills/SOURCES.md`, commit `b62c30b` |
| Art Director | Lavan top-of-class home page, step 1: benchmark the current page and 8 DTC sites on the rubric (commit `2abf7d3`) | **DONE (reviewed by CEO)**. Our page 22 of 50 vs benchmark median 30 and top 40 (Graza); photo coverage of first three viewports 0% (desktop and mobile) vs a benchmark range of 22% to 73%. Path resolved: benchmark lives in `brand/`, art in `art/`. | `ventures/lavan-electrolyte/brand/benchmark/` (`benchmark.md`, `scores.csv`, `board.png`, `screens/`, `calc/`) |
| Art Director | Lavan top-of-class home page, steps 2 and 3: renders of our own pack (labelled "Render"), licensed mood stock with licence log (commit `430b44d`) | **DONE (reviewed by CEO)**. 9 renders, DRAFT (R7 on hold); pack sizes provisional. 8 Unsplash mood images. Licence log 41 rows. Renders do not pass quality bar W2, W11, W12, B11, B12 or A2 and never run as ads. | `ventures/lavan-electrolyte/art/renders/` (`renders.md`, `pack-assumptions.md`, `png/`, `web/`), `ventures/lavan-electrolyte/art/stock/`, `ventures/lavan-electrolyte/art/image-licence-log.csv` |
| Art Director | AI imagery and video tools research for internal concepts (founder, 2026-12-07) | **IN PROGRESS** (started 2026-12-07; partial files in `art/ai-imagery/`, unreviewed). Allowed for internal concepts by [decision](decisions/2026-12-07-ai-imagery-for-internal-concepts.md). | `ventures/lavan-electrolyte/art/ai-imagery/research.md` (not yet written) |
| Art Director | Lavan top-of-class home page, step 4: art-directed page spec and rebuild | **NOT STARTED**. Waiting on founder: square-cornered buttons, font test, print mock-up (about ₹2k to ₹5k of printing per `benchmark.md`, needs founder OK), and round 6 Q3. Step 5 (paid freelance designer, about ₹25k to ₹60k) **PARKED** until the founder sees the result. | None yet. |

**Feedback loop (2026-12-07, CLAUDE.md §13):** AI imagery for internal concept work. Lesson added to `.claude/agents/art-director.md` and `.claude/agents/brand-strategist.md` ("Lessons from the founder"); note added under the AI-assisted imagery row in `playbooks/quality-bar.md`. Public rules unchanged. [Decision](decisions/2026-12-07-ai-imagery-for-internal-concepts.md).

**Feedback loop (2026-12-03, CLAUDE.md §13):** Brand Strategist got two lessons in `.claude/agents/brand-strategist.md` ("Lessons from the founder"): lead every round with big visuals and minimal text, reasoning collapsed; Lavan audience is 25 to 40 and the "superpower" feel is carried through name, symbol and voice only, never sport or performance promises (FSSAI FAQ 46). Flavour & Product Developer got one lesson in `.claude/agents/flavour-product-developer.md`: launch narrow (3 + 1 gated), wide range as variety pack and rotating drops.

**Feedback loop (2026-11-27):** the scope-check lesson (never inherit geography or segment from the brief) was added to `.claude/agents/market-researcher.md` ("Lessons from the founder") and to `playbooks/market-research.md` Stage 1 (item 1a).

**Quality bar (2026-11-26):** Founder feedback on 2026-11-26 was that the work was college-project quality and that "Mrudu" had no research behind it. The new bar is global standard: brand, website and ad work is DONE only when every must-pass item in [playbooks/quality-bar.md](playbooks/quality-bar.md) passes and at least 85% of all items pass ([decision](decisions/2026-11-26-global-quality-bar.md), [audit](ventures/mrudu-shower-softener/marketing/quality-audit.md)). Notion dropped by founder 2026-11-26; all tasks and projects are tracked here in ORG.md.

**Blocker:** Mrudu shower-cartridge form: NO-GO pending founder confirmation; all landing, brand and ad rework stopped; sample purchase not needed.

**Git:** repo at https://github.com/SudarshanYadav/venture-studio (private). Checked 2026-12-07 with `git`, not from memory. Local branch `claude/sweet-davinci-14stwn` (HEAD `430b44d`) has 30 commits not on `origin/main` (`git rev-list --count origin/main..HEAD`). No upstream is configured for the branch. The founder's words "compose the session on the branch" were read by the CEO as save or push. The CEO reports two push attempts blocked by the permission system; the Chief of Staff did not retry. Nothing has been pushed. `origin/claude/sleepy-bardeen-45dzuq` (`3ff30cd`) is 2 commits not in HEAD and is **not merged**. The CEO brief says it holds the 2026-11-29 Lavan India research ("NO-GO as briefed"), left out because it conflicts with the 2026-12-03 research. The earlier notes saying all work was pushed to `main`, and that sleepy-bardeen was merged on 2026-12-03, do not match git and are removed. Nothing is pushed by the studio; any push needs the founder's OK.

**Migration:** done 2026-11-26. The zip was unpacked in a Claude Code cloud session on the founder's personal account and pushed as commit `791d891`. Founder preferences live in [founder-preferences.md](founder-preferences.md), not per-machine memory. The calculator artifact link above is still on the old account and has not been republished; the local `ventures/mrudu-shower-softener/finance/calculator.html` is available.

## Next steps (awaiting founder direction)

1. **Founder OK on proposed agent-file changes** to enforce `playbooks/quality-bar.md` (pending).
2. **Founder to confirm the Mrudu kill.** The shower-cartridge form is NO-GO ([market research](ventures/mrudu-shower-softener/research/REPORT.md)). Founder accepts NO-GO, or runs the optional loose-resin column check (about ₹1–1.5k, [bench spec](ventures/mrudu-shower-softener/research/bench-test-spec.md)). The ₹3–5k sample purchase is no longer the next spend.
3. **Customer research missing**: no `ventures/mrudu-shower-softener/marketing/research.md`; no hook traces to a real customer quote. Name research for "Mrudu" also missing.
4. **Decide whether to screen a bathroom-softener pivot** (Stage 1 screen for Bengaluru owner-occupied borewell homes; cost ₹0, about 1 hour). CEO decision.
5. Developer applies the brand hand-off once the capacity blocker clears and the brand passes the bar.
6. Founder OKs needed: Razorpay and Meta test accounts; the ship date; seller/grievance-officer details for the policies page; Mrudu trademark check.
7. Proposed CLAUDE.md tweaks from the Chief of Staff, awaiting founder OK: the "right job?" check becomes one line inside each brief; founder reports get a fixed "Pushback raised / CEO view / founder decision?" line.
8. **Founder decisions on Lavan** ([research REPORT](ventures/lavan-electrolyte/research/REPORT.md); India only, per [India-only decision](decisions/2026-11-26-india-only.md)):
   - (a) adopt the 5-stage research structure, with the researcher's six changes ([structure-feedback.md](ventures/lavan-electrolyte/research/structure-feedback.md));
   - (b) **pricing owned by founder** (superseded ₹599 working price; agents do not set or change Lavan's price, model scenarios only when asked);
   - (c) **DECIDED 2026-12-03: Lavan chosen** over the parked salt/service subscription comparison ([decision](decisions/2026-12-03-lavan-launch-prep.md)). Whether the narrow Stage 2 runs before launch prep: CEO to confirm (Mrudu [REPORT.md §11](ventures/mrudu-shower-softener/research/REPORT.md) for the pivot option);
   - (d) optional free founder-side pass: screenshots of the Amazon.in, Blinkit and Zepto electrolyte shelves and the Meta Ad Library.
   - Lavan launch prep started 2026-12-03 (founder approved week 1).
   - Round 6 (2026-12-07): light paper carton and ring logo answered; Q3 (approve the look to polish, and take it to name and trademark steps) still open.
9. Target persona: decide after the Mrudu market screen, using its segment ranking.
10. Founder to confirm the side-income target (provisional ₹50k/month net by month 12) that drives the kill criteria.
11. Founder decision on the pivots in REPORT.md §11 (salt/service subscription screen first, recommended).
12. **Future founder decisions for Lavan launch prep** (flagged by the Recruiter, 2026-12-03; none is approved or spent yet):
    - (a) a one-off food-regulatory professional (FSSAI) before any sale;
    - (b) a trademark attorney check on the name;
    - (c) samples plus a taste panel;
    - (d) real product photography;
    - (e) packaging engineering / printer proof.
13. **Founder OKs pending (Lavan, 2026-12-03; none taken):**
    - ₹1,859 competitor benchmark purchase;
    - contact 2–3 co-packers for quotes (shortlist in `ventures/lavan-electrolyte/product/copacker-shortlist.md`);
    - food-law consultant (fee unknown);
    - IP India, domain and handle tests for the picked name, then a trademark attorney;
    - optional founder screenshots of Indian reviews.
    - **Git:** see the Git note above. No push without the founder's OK.
14. **Founder answers round 6 Q3** (approve the light-paper, ring-logo look to polish and take to the name and trademark steps). Until then it is the working direction only ([decision](decisions/2026-12-07-lavan-round6-light-paper-ring.md)).
15. **Founder decides the working name for Lavan brand files.** Brand files use Maximus (placeholder; desk verdict RED to lock, see [name check](ventures/lavan-electrolyte/brand/name-check-maximus.md)). The venture brief and index still call the placeholder Lavan. One name, one set of files: CEO to propose the fix once the founder answers.
16. **Lavan top-of-class home page** ([decision](decisions/2026-12-07-lavan-home-page-top-of-class-plan.md), approved 2026-12-07): steps 1 to 3 DONE and reviewed. Step 4 (page spec and rebuild) waits on founder OKs for square buttons, font test and a print mock-up (about ₹2k to ₹5k). Any stock purchase, shoot, render-tool spend, AI tool subscription or freelancer needs a separate founder OK. Step 5 (paid designer) parked.
16a. **AI imagery for internal concepts** ([decision](decisions/2026-12-07-ai-imagery-for-internal-concepts.md)): Art Director tools research in progress. Public and ads gate unchanged. Founder OK needed before any paid AI tool.
17. **Lavan real sample and half-day phone shoot** (Recruiter and CEO view, not yet costed or OK'd): the only route to the quality-bar photo items W2, W11, W12, B11, B12 and A2. Until it happens the rebuilt page stays DRAFT and renders do not run as ads.
