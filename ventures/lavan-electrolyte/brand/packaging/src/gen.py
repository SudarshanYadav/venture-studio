import html, math
OUT="/home/user/venture-studio/ventures/lavan-electrolyte/brand/packaging/"
D="2026-12-08"
# type: O observed on a page opened as text; S snippet/search/third-party; I inferred; C own calculation
B=[
dict(n="Humantra",cat="Electrolyte sachets (UAE, UK)",ic="box",
 st="Boxes of sachets sold per flavour; Starter Pack = 40 sachets in two flavours plus a free 1 L glass bottle (O).",
 mat="Material and finish NOT OBSERVED (text-only tool). Retail snippet: carton recyclable, sachet not; one reviewer: no tear line (S, from our 2026-12-03 teardown).",
 col="One round icon per flavour in its own colour (O). Type not observed.",
 daily="Subscription every 2, 4 or 8 weeks (O, UK). Starter bottle = a daily object.",
 back="Not observed.",
 price="UK Starter £44.80 sale / £76.00 regular for 40 sachets = £1.12 / £1.90 per sachet (C). UAE AED 184 sale for 40 = AED 4.60 (C). India price not checked.",
 take="Premium here is the starter kit and cadence, not the carton (I).",
 src=[("https://gethumantra.com/","UAE page"),("https://humantra.co.uk/","UK page")]),
dict(n="LMNT",cat="Electrolyte sticks (US)",ic="box",
 st="30-stick box; 120-stick bundle; 11 flavours, most named '... Salt' (O). Retail listing gives box size 6.54 x 4.53 x 3.11 in (S).",
 mat="Finish NOT OBSERVED. A buyer review says sticks are hard to open without scissors, another praises minimal packaging (S).",
 col="Not observed on pack. Flavour naming system is the code: one word + 'Salt' (O).",
 daily="30 sticks = a month; subscribe monthly (O).",
 back="Not observed. Site shows per-stick mg figures (O, page, not pack).",
 price="$45 per 30 = $1.50 per stick; bundle $1.13 (O).",
 take="A naming system can do the work of a colour system (I). A missing tear notch is remembered as a flaw (S).",
 src=[("https://drinklmnt.com/products/lmnt-recharge-electrolyte-drink","product page"),("https://www.packstack.io/reviews/food/lmnt-electrolyte-drink-mix","review aggregator (S)")]),
dict(n="Liquid I.V.",cat="Electrolyte sticks (US)",ic="pouch",
 st="16-stick pouch (and 2 or 3 pouches); variety pack of 4 flavours (O, S).",
 mat="Own articles say 'fully compostable sticks and 100% rPET plastic cartons' (2020 launch, updated 2024) and elsewhere 'in-store recyclable' pouch: two different claims (O). Finish NOT OBSERVED.",
 col="Playful flavour names (Lemon Lime, Cotton Candy, Popsicle Firecracker) (O). Colour not observed.",
 daily="Monthly delivery, pause or cancel (O).",
 back="Not observed.",
 price="$24.99 per 16 = $1.56; subscribe $17.50 = $1.09 (O).",
 take="Material claims drift between pages. For us: print one verified statement or none (I).",
 src=[("https://www.liquid-iv.com/products/lemon-lime-hydration-multiplier","product page"),("https://www.liquid-iv.com/articles/our-pursuit-of-total-sustainability-q-a-with-sean-lavin-vp-of-liv-mission","sustainability Q&A")]),
dict(n="AG1",cat="Daily powder (US)",ic="tin",
 st="Canister, refill pouch, and (Next Gen, May 2025) individual travel sticks with 'redesigned shape for a cleaner pour' (S). A smart canister counts scoops and triggers refill (S).",
 mat="Not observed. AG1 pages returned HTTP 429.",
 col="Green sticker flags the new formula (S). Rest not observed.",
 daily="A system: canister at home, sticks to travel, refill by subscription (S).",
 back="Not observed.",
 price="NOT OBSERVED.",
 take="Daily brands sell a home object plus a carry format plus a refill (I).",
 src=[("https://www.trendhunter.com/trends/ag1-next-gen","Trend Hunter"),("https://www.glossy.co/beauty/wellness/ag1-bets-on-clinical-studies-for-next-gen-rebrand-plans-foray-into-brick-and-mortar-retail","Glossy")]),
dict(n="Ritual",cat="Daily multivitamin (US)",ic="bottle",
 st="Bottle in a carton; see-through look made 'transparency' literal (O, Dieline, 26 Mar 2018; designers not named).",
 mat="Sources conflict: a retailer listing says recycled-plastic bottle and recycled-paper carton (S); a trend site says transparent glass bottle (S). Finish NOT OBSERVED.",
 col="Yellow and white box (S). Dieline tags blue, grey, orange, white, yellow, not mapped to products.",
 daily="'Take one capsule per day'; 30 servings; monthly subscription; 30-day money-back (O).",
 back="Ingredient traceability published ('Made Traceable') (O).",
 price="Bundle $65.25 sale; no single per-serving figure (O).",
 take="Transparency as the premium story; ritual = one a day, monthly cadence (O).",
 src=[("https://thedieline.com/?p=9888","Dieline 2018"),("https://ritual.com/products/daily-health-18-support-ritual","product page")]),
dict(n="Minimalist",cat="Skincare, India",ic="bottle",
 st="30 ml pack, 4 x 4 x 11 cm; the active % is in the product name ('Niacinamide 10%') (O).",
 mat="No material statement (O). Finish NOT OBSERVED; Art Director's benchmark crops show the front (internal).",
 col="See benchmark.md M6 (internal screenshots).",
 daily="n/a (not a daily-count product).",
 back="n/a.",
 price="₹599 MRP for 30 ml (O).",
 take="The number is the hero, which is what lets a plain pack look confident (benchmark M6).",
 src=[("https://beminimalist.co/products/niacinamide-10-with-matmarine","product page")]),
dict(n="The Whole Truth",cat="Food, India",ic="pouch",
 st="Large, readable ingredient type; a QR on the front of every pack to certifications and batch lab reports; certification badges removed from packs (O, brand post).",
 mat="Not observed.",
 col="See benchmark.md M8, M9 (internal screenshots).",
 daily="n/a.",
 back="'Every ingredient is disclosed on the pack' (brand's own file) (O).",
 price="Not fetched (host blocked).",
 take="Disclosure treated as the design, with proof one scan away (O).",
 src=[("https://thewholetruthfoods.com/learn/true-story/a-reddit-post-on-our-whey-pack-changes-answered","brand post"),("https://thewholetruthfoods.com/llms.txt","brand file")]),
dict(n="Sleepy Owl",cat="Cold brew packs, India",ic="box",
 st="Boxes of 5, 10 or 15 packs; assorted box of five flavours; flavours chosen by thumbnail (O).",
 mat="No packaging claims (O). No Dieline or Packaging of the World coverage found (searched).",
 col="Not observed.",
 daily="Pack count is the cadence; 12-month shelf life stated (O).",
 back="Not observed.",
 price="Incl. taxes: ₹749 / ₹1,279 / ₹1,919 for 5 / 10 / 15 = about ₹150 / ₹128 / ₹128 per pack (C). MRP shown at about 2x sale for 10 and 15 packs (O).",
 take="Indian shoppers already accept a count-based, assorted ritual box (I). We do not copy the MRP anchoring (price is the founder's call).",
 src=[("https://sleepyowl.co/products/cold-brew-coffee-packs-assorted","product page")]),
dict(n="Aesop",cat="Personal care (AU)",ic="bottle",
 st="Amber glass, monochrome labels, a pack 'functional and modest', approach 'largely unchanged' over the years (S). Refill in a single-material pouch, 66% less plastic (S, 2026).",
 mat="Uncoated carton and the label typefaces come from blogs, unconfirmed (S). Aesop's own pages returned 403.",
 col="One material, one ink, one label system across every product (S).",
 daily="Refill pouch for a long-lived bottle (S).",
 back="Not observed.",
 price="n/a.",
 take="Premium by constancy: the same few decisions repeated everywhere (I).",
 src=[("https://uk.assistance.aesop.com/hc/en-ie/articles/7580541242127-What-materials-do-Aesop-utilise-in-its-packaging","help page (search result)"),("https://hypebeast.com/2026/11/aesop-refills-announcement-info","Hypebeast, 2026")]),
dict(n="Vial (Presentable)",cat="Daily multivitamin (studio described as Indian)",ic="bottle",
 st="Strict modular grid; each nutrient has its own geometric form and colour; pack states a 60 count and once-daily dose (O, Dieline, 13 Feb 2026).",
 mat="Not mentioned in the article.",
 col="Primary colours with blue and red accents; restrained, pixel-stepped informational type (O).",
 daily="Count and once-daily dose printed on pack (O).",
 back="Not mentioned.",
 price="Not mentioned.",
 take="A geometric code per variant is the same move as our level ring (O).",
 src=[("https://thedieline.com/?p=557167","Dieline, 13 Feb 2026")]),
dict(n="Habits (Parker Studio)",cat="Daily supplements (Middle East)",ic="jar",
 st="Dot grid, symbol of two semicircles, saturated colour blocks overlapping the grid (O, Dieline, 29 Jul 2024).",
 mat="Dieline tag 'Plastic & PVC'; finish not stated.",
 col="Saturated blocks as 'moments of play' (O).",
 daily="Brand idea: 'a better daily rhythm'; no mechanics described (O).",
 back="Not described.",
 price="Not mentioned.",
 take="One grid plus saturated blocks reads designed, not decorated (I).",
 src=[("https://thedieline.com/parker-studio-wants-you-to-make-a-habit-of-taking-your-supplements/","Dieline, 29 Jul 2024")]),
dict(n="Olipop (Collins)",cat="Functional soda (US)",ic="can",
 st="May 2026 refresh: white outline around flavour icons, hand-drawn motifs, new palette separating two lines, layout streamlined to bring the fibre figure forward (O, Dieline, 19 May 2026).",
 mat="Can; finish not described.",
 col="Palette separates product lines; no colour-per-flavour rule stated (O).",
 daily="n/a.",
 back="n/a.",
 price="Not mentioned.",
 take="Outline round a flavour mark keeps it legible at a glance; a fact stays up front (O).",
 src=[("https://thedieline.com/olipop-launches-the-feel-good-soda-platform-complete-with-a-refreshed-identity-and-sonic-signature/","Dieline, 19 May 2026")]),
]
EXTRA=[("Graza (Gander)","Opaque squeeze bottle from kitchen tools; later added can refills and a glass option after feedback (S).","https://thedieline.com/gander-designed-graza-is-olive-oil-meant-to-be-used-on-everything/"),
("Daydreamer Coffee (ISLELESS)","Boxes modelled on field notebooks, rubber bands and corner rivets; Dieline, 30 Jun 2025 (O).","https://thedieline.com/?p=515636")]
PC=[("Restraint","Paper, one ink, one flavour colour. Colour only where it codes.","Aesop (S), Vial (O)","Yes"),
("A system, not a logo","One device that changes with the variant. Our level ring already is one.","Vial (O), Habits (O), Olipop (O)","Yes"),
("Three levels on the front","Mark, flavour, count. All else on sides and back.","Olipop (O), Minimalist (O)","Yes"),
("One tactile accent","Matte uncoated board plus one touchable detail, such as a blind deboss of the ring.","Aesop (S), our own spec (I)","Ask printer"),
("Detail in the hand","Matte stick film, tear notch both sides, flavour colour on the stick.","LMNT notch complaint (S)","Ask co-packer"),
("Disclosure as design","Readable ingredients; a QR to a real batch report once one exists.","Whole Truth (O), Ritual (O)","Yes"),
("The fact as hero","A measured figure in the name or on the front, only after lab values and wording are cleared.","Minimalist (O), Olipop (O)","After lab and FSSAI check"),
("The inside is designed","Printed inner flap and one insert card.","Humantra starter kit (O)","Ask printer"),
("A range reads as a set","Same layout, one variable. Reads from 2 m.","Olipop (O), Humantra (O)","Yes"),
("Quiet claims","No badge stack; one verified material line or none.","Liquid I.V. drift (O)","Yes, free")]
DC=[("A count that is the ritual","Print '30' large: one a day for a month. How-to-use wording to be cleared by the food-law professional.","Ritual (O), Vial (O)"),
("A day tracker","Ring dots or a day grid on the inner flap or tray. No tracker seen in the sources I could read (not a claim that none exists).","I"),
("A counter-worthy form","Stands upright, pulls from the top, looks fine next to a kettle.","LMNT, AG1 (S)"),
("Cadence in the pack","'Every 4 weeks' style delivery. Terms honest, easy to stop.","Humantra, LMNT, Ritual (O)"),
("A starter object","A bottle or caddy that makes day one feel like a kit. Needs costing.","Humantra bottle (O), AG1 canister (S)"),
("A carry format and a refill","A 5-stick carry sleeve, later a refill carton.","AG1 sticks (S), Aesop refill (S)")]
TR=[("Foil, gold, leaf and spa green","Reads as wellness cliché and as every pharmacy shelf."),
("Fruit clip-art or photos on the carton","Reads as a mass mix, and drifts toward medicine-aisle sachets."),
("A badge stack","Four to six claim badges (LMNT lists four, Ritual lists many on pages). Legal exposure and clutter."),
("Neon flavour colours at full saturation","Reads as a loud mass drink, against the quiet-premium brief."),
("Flimsy basics","Thin board that crushes, no tear notch, sticks that leak. One bad tear is remembered (LMNT review, S).")]
CON=[
dict(k="A",t="Quiet Ledger",bet="The premium-calm one",who="Someone who wants a pack that looks good on a desk and never shouts.",
 fmt="Tuck carton, 81 x 114 x 66 mm (provisional, Product Developer), 30 sticks upright in 2 columns of 15.",
 fin="Uncoated light paper board. Blind deboss of the ring on the front. One flavour-colour band at the foot. Matte stick film with the ring level printed on it.",
 mech="Inside the flap: a ring of 30 dots, one per day of the month, to tick or press out. 'One a day for a month' wording to be cleared by the food-law professional.",
 prem="Restraint, the deboss, a designed inside.",
 cost="Matches the Product Developer's BETTER spec: about 3 to 6% of the Rs 2,100 working price at 1,000 units, packaging total incl. sticks (their estimate E, low confidence, `product/packaging-formats.md` section 00).",
 risk="Deboss and uncoated board at small runs need a printer quote."),
dict(k="B",t="Matchbox Drawer",bet="The object one",who="Someone who keeps things they like looking at.",
 fmt="Printed sleeve over a sliding tray. Two rows of fifteen sticks stand upright.",
 fin="Uncoated sleeve, tray in flavour colour inside, ring cut as a pull-tab shape. Day grid printed on the tray floor.",
 mech="Pull the tray, take a stick, the grid shows what is left. Tray is reused for loose sticks.",
 prem="The slide itself, the reveal, the grid.",
 cost="Matches the Product Developer's PREMIUM rigid drawer: about 5 to 11% of the Rs 2,100 working price (their estimate E, low confidence). Affordable on cost; the question is whether it earns its place.",
 risk="Fit tolerance and courier crush. Needs a physical dummy before any art."),
dict(k="C",t="Counter Caddy + Refill",bet="The ritual-system one",who="Someone who wants a daily set-up, not a box.",
 fmt="First order: a small desk caddy in light paper or tin plus sticks. Later orders: a slim refill carton.",
 fin="Caddy: matte, ring on the lid. Refill carton: same layout as A, plainer, lower cost.",
 mech="The caddy holds a week of sticks and a 7-day tracker. The refill carton holds the 30-stick month and prints 'every 4 weeks'.",
 prem="A set, not a sachet box. Refill logic follows Aesop (S).",
 cost="Not costed by the Product Developer. HYPOTHESIS: higher on order one (caddy), the refill carton near the GOOD or BETTER tier.",
 risk="Needs Product Developer costing and a founder budget call. HYPOTHESIS that refill suits sticks."),
]
def e(s): return html.escape(s)
# ---------- markdown ----------
m=[]
m.append(f"# Packaging teardown: what makes a daily-use pack read premium (DRAFT)\n\nDate: {D} | Author: Brand Strategist | Step 1 of the packaging plan. Feeds step 3 (2 to 3 pack directions rendered by the Art Director).\nName is a placeholder (uncleared).\n\n**UPDATE 2026-12-08 (founder decisions, via CEO):** (1) the pack is a **30-stick monthly box**, so the daily and monthly mechanic is central to every concept; (2) **working price Rs 70 per serving, about Rs 2,100 per box incl. taxes**, founder-set, for positioning only (I do not set it; it is not a recommendation); (3) mock-ups must **look real**: back panel and sticks carry realistic FSSAI-style labelling with obvious dummy values (section 5). Concept pages and sketches below are updated for these three points; the teardown of the 12 packs (section 2) is unchanged.\n\n Pack costing belongs to the Flavour and Product Developer (`product/packaging-formats.md`); I give relative cost only.\n\n**Tags:** O = observed on a page I opened (as text), S = snippet, search result or third-party listing, I = inferred by me, C = my arithmetic from observed numbers. All pages accessed {D}.\n\n**Method limit (read first):** my fetch tool returns text, not images. I did not see any pack. Finish (soft-touch, emboss, foil), colour and type are therefore marked NOT OBSERVED unless a publication stated them. The cues below mix what sources state with my craft judgement, and each says which. Holding five real packs is the missing step (see Needs founder OK).\n\n**Is this the right next step?** Yes, with two changes. (1) Do it with real packs in hand, not only text. (2) Do not render until the founder reacts to the three concepts in words and sketches (section 4); the Art Director then renders the pick. The pack also depends on the stick format and the label content from the Product Developer, and the name may change, so the system is built name-agnostic (ring plus a word slot).\n")
m.append("## 1. Top five cues (answer first)\n1. Restraint: paper, one ink, colour only as the flavour code.\n2. A coded system, not a logo: the level ring changes with the flavour.\n3. Three levels on the front: mark, flavour, count.\n4. One tactile accent, one designed inside.\n5. A 30-day count with a day tracker on the pack.\n")
m.append("## 2. Teardown (12 packs)\n")
for b in B:
    m.append(f"### {b['n']} ({b['cat']})\n- Structure: {b['st']}\n- Material and finish: {b['mat']}\n- Colour and type: {b['col']}\n- Daily ritual cue: {b['daily']}\n- Back, insert: {b['back']}\n- Price per serving: {b['price']}\n- Lesson for us: {b['take']}\n- Sources ({D}): "+"; ".join(f"[{l}]({u})" for u,l in b['src'])+"\n")
m.append("Also noted (not in the 12): "+"; ".join(f"{n}: {t} [{u}]({u})" for n,t,u in EXTRA)+"\n")
m.append("Price per serving is in each brand's own currency and market; not converted, and not a pointer to ours.\n")
m.append("## 3. Synthesis\n### Premium cues (10)\n| # | Cue | What it means | Seen in | Affordable at small run? |\n|---|---|---|---|---|")
for i,(a,b_,c,d) in enumerate(PC,1): m.append(f"| P{i} | {a} | {b_} | {c} | {d} |")
m.append("\n### Daily cues (6)\n| # | Cue | What it means | Seen in |\n|---|---|---|---|")
for i,(a,b_,c) in enumerate(DC,1): m.append(f"| D{i} | {a} | {b_} | {c} |")
m.append("\n### Cheap-looking traps (5)\n| # | Trap | Why |\n|---|---|---|")
for i,(a,b_) in enumerate(TR,1): m.append(f"| T{i} | {a} | {b_} |")
m.append("\nSmall-run note (S): Indian converters with digital presses exist (Parksons, HP Indigo 30000, [PrintWeek India](https://printweek.in/news/parksons-is-first-in-india-with-the-hp-indigo-30000-41883)); a 2019 model put the digital versus offset crossover near 6,000 sheets (S, via search). No published MOQ for soft-touch stick film or deboss was found, so every 'Ask printer' cue needs a written quote.\n")
m.append("## 4. Three candidate pack concepts (words and sketches; for the founder to react to)\n")
for c in CON:
    m.append(f"### {c['k']}. {c['t']} ({c['bet']})\n- For: {c['who']}\n- Format: {c['fmt']}\n- Finish: {c['fin']}\n- Daily mechanic: {c['mech']}\n- What makes it feel premium: {c['prem']}\n- Cost relative to a plain tuck carton: {c['cost']}\n- Risk: {c['risk']}\n")
m.append("Sketches are in `teardown.html` (original SVG, illustrative concept, not a render).\n")
m.append("""## 5. Back panel and stick: realistic dummy label (internal concept only, not legally exact)
Source for the element list: FSSAI Labelling and Display Regulations 2020 as summarised in search results (S: [FSSAI compendium PDF](https://www.fssai.gov.in/upload/uploadfiles/files/Compendium_Labelling_Display_04_01_2022.pdf), [FSSAI FAQ 2023](https://mail.fssai.gov.in/upload/uploadfiles/files/FAQ_Labelling_Display_01_11_2023.pdf)) and the Product Developer's checklist (`product/fssai-route.md` section 5, which warns it is the 2011 list and unverified). I did not open the 2020 text. A food-law professional verifies everything before print; the Product Developer sources the real content.

| Element | Dummy value on the mock-up | Where |
|---|---|---|
| Name of the food | Powdered drink mix, orange flavour [category wording per professional] | Front and back |
| Ingredients | Sodium chloride, potassium citrate, magnesium citrate, citric acid, flavour, [dummy] | Back |
| Declaration | Contains added flavour [per professional] | Back |
| Nutrition information per serving (5 g, provisional) | Energy XX kcal; carbohydrate XX g; total sugars XX g; added sugars XX g; protein XX g; fat XX g; sodium XX mg; potassium XX mg; magnesium XX mg | Back |
| How to use | Mix 1 stick in 250 to 300 ml water [wording per professional] | Back |
| Storage | Store in a cool, dry place | Back |
| Net quantity | 30 sticks x 5 g = 150 g (5 g provisional) | Front and back |
| MRP | Rs 2,100 incl. of all taxes (working price) | Back, stick |
| Batch, manufacture, best before | LV0001; MM/YYYY; 12 months from packing [shelf life unproven] | Back, stick |
| FSSAI logo and licence | "FSSAI logo here" box; Lic. No. 1XXXXXXXXXXXXX | Back, stick |
| Veg mark | Green square with a green circle (generic), at least 4 mm on this panel size [verify] | Front corner, stick |
| Manufactured by | [co-packer name, address, licence] | Back |
| Marketed by | [brand owner name, address] | Back |
| Customer care | [phone], [email] | Back |

Labelling words I did not use: no health, effect, sugar or "natural" claim. "Energy" appears only as the nutrition-table field name.
""")
m.append("## 5b. Working price and positioning (founder-set, positioning only)\nRs 70 per serving is the founder's working price. For orientation, observed per-serving prices elsewhere (own currencies, not converted, section 2): Liquid I.V. $1.56 (one-time) and $1.09 (subscribe); LMNT $1.50 and $1.13 on the bundle; Humantra UK £1.12 on sale and £1.90 regular (C); Sleepy Owl about Rs 128 to 150 per cold brew pack, a different category. The Product Developer notes Rs 70 is about 5 to 6 times a Fast&Up tablet, so **the pack has to justify the price in the hand**. For design that moves P4 (tactile accent), P5 (detail in the hand), P8 (designed inside) from nice-to-have to required, and favours at least the BETTER tier in `product/packaging-formats.md`. A Rs 2,100 first purchase is a considered purchase: the pack also has to carry trust (disclosure, batch report QR) and honest pre-order terms.\n")
m.append("## 6. Not verified\n- No pack seen or held; finish and type unobserved. AG1 and Whole Truth product pages blocked (429, host not allowed). Aesop pages 403. Dieline pages for Ritual and Olipop were partly paywalled or thin.\n- Printer MOQ and cost for deboss, soft-touch, inside print: not asked (no contact allowed).\n- Reading, five-second and Kannada, Hindi, Tamil, Telugu checks: NOT RUN.\n- No third-party images used or stored.\n")
open(OUT+"teardown.md","w").write("\n".join(m))
# ---------- html ----------
INK="#14201B";PAPER="#F4F2EC";MUT="#4A4E46"
def icon(t):
    s={"box":'<rect x="14" y="10" width="36" height="44" rx="2"/><path d="M14 22h36"/>',
    "pouch":'<path d="M18 10h28l-3 44H21z"/><path d="M18 18h28"/>',
    "bottle":'<rect x="24" y="8" width="16" height="8"/><rect x="18" y="16" width="28" height="40" rx="4"/>',
    "tin":'<rect x="16" y="16" width="32" height="38" rx="3"/><rect x="14" y="10" width="36" height="8" rx="2"/>',
    "jar":'<rect x="16" y="14" width="32" height="40" rx="6"/><rect x="18" y="8" width="28" height="7" rx="2"/>',
    "can":'<rect x="20" y="10" width="24" height="44" rx="4"/><path d="M20 18h24M20 46h24"/>'}[t]
    return f'<svg viewBox="0 0 64 64" width="54" height="54" fill="none" stroke="{INK}" stroke-width="2" aria-hidden="true">{s}</svg>'
FL=["#F2D22E","#EE6A1F","#7BAE3F"]
def ring(cx,cy,r,level,col,sw=3):
    # level ring: circle outline with fill level (clip)
    cid=f"c{cx}{cy}{r}{int(level*10)}{abs(hash(col))%999}"
    y=cy+r-2*r*level
    return (f'<defs><clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>'
            f'<rect x="{cx-r}" y="{y}" width="{2*r}" height="{2*r*level+1}" fill="{col}" clip-path="url(#{cid})"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="{sw}"/>')
def sk(k):
    if k=="A":
        o=f'<rect x="20" y="14" width="162" height="228" fill="#F6F1E7" stroke="{INK}" stroke-width="2"/>'
        o+=ring(101,100,34,0.66,FL[1],3)
        o+=f'<text x="101" y="170" text-anchor="middle" font-size="20" font-weight="700" fill="{INK}" font-family="Helvetica,Arial,sans-serif">maximus</text><text x="101" y="190" text-anchor="middle" font-size="11" fill="{MUT}" font-family="Helvetica,Arial,sans-serif">orange · 30 sticks</text>'
        o+=f'<rect x="20" y="216" width="162" height="26" fill="{FL[1]}"/>'
        # open flap with 20 dots ring
        o+=f'<rect x="200" y="14" width="150" height="104" fill="#F6F1E7" stroke="{INK}" stroke-width="2"/>'
        for i in range(30):
            a=2*math.pi*i/30-math.pi/2; o+=f'<circle cx="{275+34*math.cos(a):.1f}" cy="{66+34*math.sin(a):.1f}" r="3" fill="none" stroke="{INK}" stroke-width="1.2"/>'
        o+=f'<text x="275" y="70" text-anchor="middle" font-size="11" fill="{INK}" font-family="Helvetica,Arial,sans-serif">30</text><text x="275" y="136" text-anchor="middle" font-size="10" fill="{MUT}" font-family="Helvetica,Arial,sans-serif">inner flap: tick a dot a day</text>'
        return o
    if k=="B":
        o=f'<rect x="20" y="60" width="200" height="150" fill="#F6F1E7" stroke="{INK}" stroke-width="2"/>'
        o+=ring(120,120,28,0.66,FL[1],3)
        o+=f'<text x="120" y="180" text-anchor="middle" font-size="18" font-weight="700" fill="{INK}" font-family="Helvetica,Arial,sans-serif">maximus</text>'
        o+=f'<rect x="228" y="90" width="150" height="100" fill="{FL[1]}" stroke="{INK}" stroke-width="2"/>'
        for r_ in range(2):
            for i in range(15):
                o+=f'<rect x="{236+i*9.4}" y="{98+r_*44}" width="6" height="36" fill="#F6F1E7" stroke="{INK}" stroke-width="1"/>'
        o+=f'<text x="303" y="210" text-anchor="middle" font-size="10" fill="{MUT}" font-family="Helvetica,Arial,sans-serif">tray slides out; day grid on the floor</text>'
        return o
    o=f'<rect x="30" y="80" width="130" height="150" rx="14" fill="#F6F1E7" stroke="{INK}" stroke-width="2"/><rect x="26" y="64" width="138" height="22" rx="8" fill="#F6F1E7" stroke="{INK}" stroke-width="2"/>'
    o+=ring(95,150,26,0.66,FL[1],3)
    o+=f'<text x="95" y="204" text-anchor="middle" font-size="14" font-weight="700" fill="{INK}" font-family="Helvetica,Arial,sans-serif">maximus</text>'
    o+=f'<rect x="220" y="60" width="64" height="170" fill="#F6F1E7" stroke="{INK}" stroke-width="2"/><rect x="220" y="204" width="64" height="26" fill="{FL[1]}"/>'
    o+=ring(252,110,16,0.66,FL[1],2)
    o+=f'<text x="252" y="170" text-anchor="middle" font-size="9" fill="{MUT}" font-family="Helvetica,Arial,sans-serif">refill</text><text x="252" y="182" text-anchor="middle" font-size="9" fill="{MUT}" font-family="Helvetica,Arial,sans-serif">every 4 weeks</text>'
    o+=f'<text x="95" y="250" text-anchor="middle" font-size="10" fill="{MUT}" font-family="Helvetica,Arial,sans-serif">caddy, first order</text>'
    return o

def backsvg():
    f="font-family='Helvetica,Arial,sans-serif'"
    o=f'<rect x="10" y="10" width="300" height="400" fill="#F6F1E7" stroke="{INK}" stroke-width="2"/>'
    lines=[("Powdered drink mix, orange flavour",13,True),("Ingredients: sodium chloride, potassium citrate,",9,False),("magnesium citrate, citric acid, flavour, [dummy]",9,False),("Contains added flavour [dummy]",9,False),("How to use: mix 1 stick in 250 to 300 ml water",9,False),("Store in a cool, dry place",9,False)]
    y=38
    for t,sz,b_ in lines:
        o+=f'<text x="22" y="{y}" font-size="{sz}" font-weight="{700 if b_ else 400}" fill="{INK}" {f}>{e(t[:62])}</text>'; y+=18
    o+=f'<rect x="22" y="{y}" width="170" height="124" fill="none" stroke="{INK}" stroke-width="1.5"/><text x="28" y="{y+14}" font-size="8.5" font-weight="700" fill="{INK}" {f}>Nutrition information, per serving (5 g)</text>'
    rows=["Energy  XX kcal","Carbohydrate  XX g","  of which total sugars  XX g","  of which added sugars  XX g","Protein  XX g   Fat  XX g","Sodium  XX mg","Potassium  XX mg","Magnesium  XX mg"]
    for i,t in enumerate(rows):
        o+=f'<line x1="22" x2="192" y1="{y+20+i*12.8}" y2="{y+20+i*12.8}" stroke="{INK}" stroke-width=".6"/><text x="28" y="{y+30+i*12.8}" font-size="8.5" fill="{INK}" {f}>{e(t)}</text>'
    # right column
    o+=f'<rect x="206" y="{y}" width="92" height="40" fill="none" stroke="{INK}" stroke-width="1"/><text x="252" y="{y+17}" text-anchor="middle" font-size="9" fill="{INK}" {f}>FSSAI logo here</text><text x="252" y="{y+32}" text-anchor="middle" font-size="6.5" fill="{INK}" {f}>Lic. No. 1XXXXXXXXXXXXX</text>'
    o+=f'<rect x="206" y="{y+48}" width="18" height="18" fill="none" stroke="#0A7B2E" stroke-width="1.5"/><circle cx="215" cy="{y+57}" r="5" fill="#0A7B2E"/><text x="230" y="{y+60}" font-size="8" fill="{INK}" {f}>veg mark</text>'
    o+=f'<text x="206" y="{y+84}" font-size="8" fill="{INK}" {f}>Batch LV0001</text><text x="206" y="{y+96}" font-size="8" fill="{INK}" {f}>MFD MM/YYYY</text><text x="206" y="{y+108}" font-size="8" fill="{INK}" {f}>Best before 12 months</text>'
    y2=y+140
    for t in ["Net quantity: 30 sticks x 5 g = 150 g (dummy)","MRP Rs 2,100 incl. of all taxes (working price)","Manufactured by: [co-packer, address, licence]","Marketed by: [brand owner, address]","Customer care: [phone] [email]"]:
        o+=f'<text x="22" y="{y2}" font-size="9" fill="{INK}" {f}>{e(t)}</text>'; y2+=15
    o+=f'<rect x="232" y="{y+126}" width="66" height="60" fill="none" stroke="{INK}" stroke-width="1"/><text x="265" y="{y+157}" text-anchor="middle" font-size="6.5" fill="{MUT}" {f}>QR: batch report</text>'
    return o
def sticksvg():
    f="font-family='Helvetica,Arial,sans-serif'"
    o=f'<rect x="10" y="6" width="84" height="330" fill="{FL[1]}" stroke="{INK}" stroke-width="1.5"/>'
    for yy in (6,330): o+=f'<path d="M10 {yy+(4 if yy==6 else -4)}h84" stroke="{INK}" stroke-dasharray="2 2"/>'
    o+=ring(52,66,22,0.66,"#F6F1E7",2.5)
    o+=f'<text x="52" y="116" text-anchor="middle" font-size="12" font-weight="700" fill="{INK}" {f}>maximus</text><text x="52" y="132" text-anchor="middle" font-size="9" fill="{INK}" {f}>orange · 5 g</text>'
    for i,t in enumerate(["Batch LV0001","MFD MM/YYYY","BB 12 months","MRP Rs 70 incl. taxes","Lic. 1XXXXXXXXXXXXX","[FSSAI logo]"]):
        o+=f'<text transform="translate(52,{160+i*28}) " text-anchor="middle" font-size="7" fill="{INK}" {f}>{e(t)}</text>'
    o+=f'<rect x="20" y="318" width="10" height="10" fill="none" stroke="{INK}"/><circle cx="25" cy="323" r="3" fill="{INK}"/>'
    return o
H=[]
H.append(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Packaging teardown (internal DRAFT)</title><style>
:root{{--ink:{INK};--bg:{PAPER};--mut:{MUT};--line:#D2D0C8}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Helvetica,Arial,sans-serif}}
.w{{max-width:1180px;margin:0 auto;padding:28px 24px 60px}}
.tag{{display:inline-block;border:1px solid var(--ink);padding:2px 8px;font-size:12px;margin-right:6px}}
h1{{font-size:clamp(34px,6vw,64px);line-height:1;margin:18px 0 8px;letter-spacing:-.02em}}
h2{{font-size:clamp(24px,3.4vw,38px);margin:54px 0 16px;letter-spacing:-.01em}}
.big{{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}}
.big div{{border:1px solid var(--ink);padding:18px 14px;min-height:150px;background:#fff}}
.big b{{font-size:34px;display:block}}.big span{{font-size:18px;font-weight:700;line-height:1.2}}
.cards{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}}
.card{{background:#fff;border:1px solid var(--line);padding:14px}}
.card h3{{margin:6px 0 2px;font-size:18px}}.card small{{color:var(--mut)}}
.chips{{margin:8px 0}}.chips i{{font-style:normal;display:block;font-size:13px;border-top:1px solid var(--line);padding:4px 0}}
details{{margin-top:6px;font-size:13px}}summary{{cursor:pointer;font-weight:700}}
details p{{margin:6px 0}}a{{color:var(--ink)}}
.con{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}}.con>div{{background:#fff;border:1px solid var(--ink);padding:14px}}
.con h3{{margin:4px 0}}.con svg{{width:100%;height:auto;background:#ECEAE4}}
.tr{{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}}.tr div{{border:1px dashed var(--ink);padding:12px;font-weight:700}}
.dc{{display:grid;grid-template-columns:repeat(6,1fr);gap:10px}}.dc div{{background:#fff;border:1px solid var(--line);padding:12px;font-weight:700;font-size:15px}}
table{{border-collapse:collapse;width:100%;font-size:13px}}td,th{{border:1px solid var(--line);padding:6px;text-align:left;vertical-align:top}}
.q li{{margin:8px 0;font-size:18px}}
@media(max-width:900px){{.big,.cards,.con,.tr,.dc{{grid-template-columns:1fr 1fr}}}}@media(max-width:560px){{.big,.cards,.con,.tr,.dc{{grid-template-columns:1fr}}}}
</style></head><body><div class="w">
<span class="tag">DRAFT</span><span class="tag">Internal reference</span><span class="tag">Illustrative concept, not photography</span>
<h1>What makes a daily pack feel premium</h1>
<p style="font-size:20px;max-width:760px">Twelve packs read. Five cues to build on. Three pack ideas to react to before anything is rendered.</p>
<h2>Five cues to build on</h2><div class="big">
<div><b>1</b><span>Restraint. Paper, one ink, colour only as the flavour code.</span></div>
<div><b>2</b><span>A system, not a logo. The level ring changes with the flavour.</span></div>
<div><b>3</b><span>Three levels on the front: mark, flavour, count.</span></div>
<div><b>4</b><span>One touchable accent. One designed inside.</span></div>
<div><b>5</b><span>A 30-day count with a day tracker on the pack.</span></div></div>
<h2>Three pack ideas</h2><div class="con">''')
for c in CON:
    H.append(f'<div><span class="tag">{c["k"]}</span><h3>{e(c["t"])}</h3><p style="margin:0 0 8px"><b>{e(c["bet"])}</b></p><svg viewBox="0 0 400 270" role="img" aria-label="Sketch of concept {c["k"]}, illustrative">{sk(c["k"])}</svg><div class="chips"><i><b>Format</b> {e(c["fmt"])}</i><i><b>Finish</b> {e(c["fin"])}</i><i><b>Daily</b> {e(c["mech"])}</i><i><b>Cost vs plain carton</b> {e(c["cost"])}</i></div><details><summary>For whom, premium source, risk</summary><p>{e(c["who"])}</p><p>Premium from: {e(c["prem"])}</p><p>Risk: {e(c["risk"])}</p></details></div>')
H.append('</div><p style="font-size:13px;color:var(--mut)">Sketches are original SVG. Name "maximus" is an uncleared placeholder. Ring level shows orange at two thirds. No price shown.</p>')
H.append('<h2>Back panel and stick, dummy label</h2><div class="con" style="grid-template-columns:2fr 1fr 2fr"><div><svg viewBox="0 0 320 420" aria-label="Back panel with dummy FSSAI-style label, illustrative concept">'+backsvg()+'</svg></div><div><svg viewBox="0 0 104 342" aria-label="Stick back with dummy label, illustrative">'+sticksvg()+'</svg></div><div><p><b>Internal concept.</b> Values are dummy (XX, LV0001, 1XXXXXXXXXXXXX) and not legally exact. Real content comes from the Product Developer; a professional verifies before print.</p><p><b>Working price</b> Rs 70 per serving, Rs 2,100 per box, founder-set, positioning only.</p><p>The same label layout fits all three concepts.</p></div></div>')
H.append('<h2>Questions for you</h2><ol class="q"><li>Which idea do we render first: A, B, C, or a mix?</li><li>Is the pack a thing people keep (B, C), or a clean carton (A)? At Rs 2,100 the rigid drawer is affordable on cost alone.</li><li>OK to buy 4 to 6 real packs for hands-on handling (cost not known yet)? Needs your OK.</li></ol>')
H.append('<h2>Daily cues</h2><div class="dc">'+"".join(f'<div>{e(a)}</div>' for a,_,_ in DC)+'</div>')
H.append('<h2>Five traps</h2><div class="tr">'+"".join(f'<div>{e(a)}</div>' for a,_ in TR)+'</div>')
H.append('<h2>The twelve packs</h2><div class="cards">')
for b in B:
    H.append(f'<div class="card">{icon(b["ic"])}<h3>{e(b["n"])}</h3><small>{e(b["cat"])}</small><div class="chips"><i><b>Daily cue</b> {e(b["daily"])}</i><i><b>Lesson</b> {e(b["take"])}</i></div><details><summary>Structure, finish, price, sources</summary><p><b>Structure</b> {e(b["st"])}</p><p><b>Material, finish</b> {e(b["mat"])}</p><p><b>Colour, type</b> {e(b["col"])}</p><p><b>Back, insert</b> {e(b["back"])}</p><p><b>Price per serving</b> {e(b["price"])}</p><p>'+" ".join(f'<a href="{u}">{e(l)}</a>' for u,l in b["src"])+'</p></details></div>')
H.append('</div><details style="margin-top:30px"><summary>Ten premium cues, with source and cost</summary><table><tr><th>#</th><th>Cue</th><th>Meaning</th><th>Seen in</th><th>Small run?</th></tr>'+"".join(f'<tr><td>P{i}</td><td>{e(a)}</td><td>{e(b_)}</td><td>{e(c)}</td><td>{e(d)}</td></tr>' for i,(a,b_,c,d) in enumerate(PC,1))+'</table></details>')
H.append('<details><summary>Method and limits</summary><p>Tags: O observed on a page opened as text; S snippet or third-party; I inferred; C my arithmetic. Accessed 2026-12-08. My fetch tool returns text, so no pack was seen; finish, colour and type are marked not observed unless a publication stated them. No third-party image is used here. Price per serving is in each brand\'s own currency and does not point to ours. Full detail: teardown.md.</p></details></div></body></html>')
open(OUT+"teardown.html","w").write("".join(H))
