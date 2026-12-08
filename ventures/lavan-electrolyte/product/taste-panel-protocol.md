# Taste-panel protocol: simple home panel (15 to 20 adults)
Date: 2026-12-03 | Author: Flavour & Product Developer | Version 1. Results template: `taste-panel-results-template.csv`.
Method names (ISO 8589 test-room guidance, ISO 11136 hedonic testing, ISO 8586 assessor selection, 9-point hedonic and 5-point just-about-right scales) are cited by name from general knowledge; I did not open the standards (Low confidence on exact scope). This protocol is a cheap directional test, not a validated consumer study.

## 1. What this test can and cannot say
- **Can:** rank 3 to 4 prototypes against a market benchmark, find which flavours have a taste problem (too sweet, too salty, aftertaste, mixing), and decide which flavours get a second sample round.
- **Cannot:** support any marketing claim such as "tastes better than X". With 15 to 20 people, one person moves a percentage by 5 to 7 points. A comparative claim needs a documented blind test of larger size and a professional's OK.
- **Cannot:** estimate Indian demand or price acceptance.

## 2. Compliance and safety gates (do these first)
1. **Sample source.** Tasting samples must come from an FSSAI-licensed manufacturer with a batch record and a basic microbiology result. **Do not serve samples made in a home kitchen or by an unlicensed party.** Whether giving free, unlabelled samples to non-household adults is acceptable before the brand holds a licence is **Unknown; flagged for the professional (founder-paid).** Do not sell, charge or take pre-orders at the tasting.
2. **Consent.** Written consent: purpose, voluntary, can stop any time, ingredient list given on request, data stored without names. No minors (18+ only). No incentives beyond a small thank-you; anything of value is a founder decision.
3. **Screening (exclude if any apply):** food allergy or intolerance to any ingredient on the sample sheet; told by a doctor to restrict salt or potassium; kidney disease; pregnant; diabetes (the sample is low-sugar but not tested for this audience); taking medication that a doctor has said interacts with salt or potassium. Reason: safety of an ingredient load, not a benefit claim. Keep a written yes/no sheet.
4. **Who:** 15 to 20 adults aged 21 to 45 who buy or would buy a flavoured drink mix, electrolyte sachet, or similar at least once a month; mix of genders; **not friends and family if avoidable**; no one who works in food or marketing. Recruit through the founder's wider circle (colleague-of-colleague) or a community group; the founder decides.

## 3. Setup
- One session of about 45 minutes per flavour family; no more than 4 samples per person per session; at least 15 minutes between sessions (so 3 flavours means 3 sessions, same day or different days).
- Room: quiet, clean, well lit, no cooking smells; each person at a separate spot, no talking until finished.
- Water: bottled drinking water, same brand and temperature (about 25-28 C) for every sample; 250 ml per stick (or per tablet) measured in a measuring jug.
- Serving: 60 ml per sample in clear plastic cups, coded with random 3-digit numbers (draw from a list; never 123 or 111). Samples mixed 5 minutes before tasting by one organiser who is not the scorer; same stir time (10 s) for all.
- Rinse and rest: unsalted plain cracker and plain water between samples; wait 2 minutes between samples; a spit cup is available. Do not allow strongly flavoured food or drink for 30 minutes before.
- Benchmark: one commercial product of the same flavour family bought from the market (for nimbu: HydraSalt Cucumber Lemonade or Fast&Up Lime & Lemon; for orange: Fast&Up Orange). Keep their pack out of sight.

## 4. Design
- Method: sequential monadic, blind, one sample at a time, balanced order.
- For 4 samples per session (for example P1 our sample, P2 our second variant, B1 benchmark 1, B2 benchmark 2) use this order of letters for each group of 5 people (Williams design; each sample appears once in every position and each follows every other once):
| Group | 1st | 2nd | 3rd | 4th |
|---|---|---|---|---|
| 1 | A | B | D | C |
| 2 | B | C | A | D |
| 3 | C | D | B | A |
| 4 | D | A | C | B |
Map A, B, C, D to the four samples by drawing lots on the day, and record the map in a sealed note until scoring ends. With 15 people, use 3 groups and drop group 4's last row, noting that balance is then imperfect.

## 5. Scoring sheet (one per sample)
1. Overall liking: 9-point hedonic scale (1 = dislike extremely, 5 = neither like nor dislike, 9 = like extremely).
2. Flavour liking: same 9-point scale.
3. Just-about-right (5-point: 1 = far too weak/low, 3 = just about right, 5 = far too strong/high) for: sweetness, saltiness, sourness (tang), flavour intensity.
4. Aftertaste: none / slight and fine / noticeable and unpleasant.
5. Dissolving: clean / some clumps / residue (the organiser records this at pour time, not the panelist).
6. Would you drink this regularly? 5-point (1 = definitely not, 5 = definitely).
7. Open comments: "What did you like or dislike? Say it in your own words." Ask one line only; write verbatim, no names.
At the end of the session: "Which of today's samples would you pick, and why?" (Open.)

## 6. Pass bar (fixed before tasting; do not change after seeing results)
A prototype passes only if all five hold (proposed values; n is 15 to 20, so these are thresholds for a go or revise decision, not statistics):
1. Mean overall liking is 6.5 or higher.
2. At least 60% of panelists score overall liking 7 to 9.
3. For sweetness and saltiness: at least 60% choose "just about right" (3) and neither "too much" side (4 or 5) exceeds 25%. For sourness: at least 50% just about right.
4. "Noticeable and unpleasant" aftertaste is chosen by no more than 25%.
5. Mean overall liking is within 0.5 of the better benchmark, or higher.
Decision: pass means the flavour moves to round 2 (small tweaks); fail on 3 means adjust the failing attribute; fail on 1 or 2 means drop the flavour for now. Panel results are never used to claim superiority.

## 7. Cost (estimates and quotes, founder OK needed)
- Benchmark packs (Nykaa shelf prices 2026-12-03, O): Fast&Up Reload Orange ₹247, HydraSalt Cucumber Lemonade ₹639, Liquid I.V. Lemon Lime 3 sticks ₹320, What's Up Wellness assorted ₹399, Plix Tender Coconut ₹254; total ₹1,859 (recomputed; add ₹405 for a sugar-free Liquid I.V. 3-pack = ₹2,264). One pack of each covers 3 flavour sessions.
- Prototype samples: cost Unknown until quotes.
- Cups, cracker, water, printed sheets: estimated at a few hundred rupees (I, L).

## 8. After the panel
Fill `taste-panel-results-template.csv`, compute means and percentages, write one page: pass or fail per sample with the numbers, the top 3 verbatim comments, and the change to try next. Keep the raw sheets (no names).
