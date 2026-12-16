"""Builds customer-voice.md from the captured Flipkart review corpus (raw/flipkart/2026-11-29/reviews-*.json).
Every quote is looked up as an exact substring (after HTML-entity decoding) of a captured review; a pick that is not found is
printed as MISSING and left out, so the file only ever contains verbatim text. Reviewer names are not in the corpus (removed at capture).
Run from research/:  python3 -I calc/build_customer_voice.py"""
import glob, json, os, re, html, collections
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SCR = "/tmp/claude-0/-home-user-venture-studio/d238b020-9aa2-5fe4-b101-2b00797d1447/scratchpad"
urls = [l.strip() for l in open(SCR + "/urls2.txt") if l.strip()]
slug_url = {re.sub(r"[^a-z0-9]+", "-", u.split("/")[3])[:50]: u for u in urls}

def family(slug):
    for key, name in [("glucon", "Glucon-D"), ("fast-up", "Fast&Up Reload"), ("wellversed", "Wellversed OSMO"), ("xlr8", "XLR8"), ("dr-morepen", "Dr. Morepen"),
                      ("pii", "PII"), ("supply6", "Supply6"), ("tang", "Tang"), ("electral", "Electral"), ("muscleblaze", "MuscleBlaze Hydr8"),
                      ("diet-gear", "Diet Gear"), ("wild-buck", "Wild Buck isotonic"), ("sainebio", "sainebio Nano")]:
        if key in slug: return name
    return slug[:15]
corpus = {}
for f in sorted(glob.glob(R + "/raw/flipkart/2026-11-29/reviews-*.json")):
    slug = os.path.basename(f)[len("reviews-"):-5]
    if re.search(r"digezyme|weight-gainer|pre-workout", slug): continue
    for r in json.load(open(f)):
        k = ((r.get("title") or "").lower()[:60], (r.get("text") or "").lower()[:100])
        corpus.setdefault(k, dict(r, slug=slug, fam=family(slug), text=html.unescape(r.get("text") or "")))
rows = list(corpus.values())

# listing key table: (family) -> review page URL and rating count of the listing the quote came from
def listing_info(slug):
    u = slug_url.get(slug); pj = f"{R}/raw/flipkart/2026-11-29/product-{slug}.json"; n = None
    if os.path.exists(pj):
        h = json.load(open(pj)).get("histogram", {})
        n = sum(v for k, v in h.items() if "." not in str(k))
    ru = u.replace("/p/", "/product-reviews/") if u else None
    return ru, n

# (theme code, family, exact excerpt, flag)
PICKS = [
 # A. why people buy (the problem being solved)
 ("A", "Dr. Morepen", "Helps beat tiredness quickly and keeps you feeling hydrated, especially on busy or hot days.", ""),
 ("A", "Dr. Morepen", "This mix give instant hydration in this summer.", ""),
 ("A", "Dr. Morepen", "Great alternative to plain ORS if you want quick energy with good taste, though slightly sweet", ""),
 ("A", "Glucon-D", "Very refreshing drink which brings instant energy after coming back from school and office.", ""),
 ("A", "Wellversed OSMO", "Best for runners, don't use ors pouch use it", ""),
 ("A", "Wellversed OSMO", "Good option after exercise or during dehydration.", ""),
 ("A", "Diet Gear", "Wonderful product for people who workout in the gym, stay outdoors for work related purpose etc.", "T"),
 ("A", "Diet Gear", "After back-to-back 10 k sessions this month, I kept finishing light-headed and crampy...", "T"),
 ("A", "Diet Gear", "I bought these electrolyte tablets for my mother, and she loves them!", ""),
 ("A", "XLR8", "Xlr8 is a very good product after post consumption Running it's prevents from dehydration", ""),
 # B. taste: liked vs disliked
 ("B", "Dr. Morepen", "The taste is too good and i like that it doesn't have any artificial colors which is a good thing", ""),
 ("B", "Wellversed OSMO", "Taste  is genuinely like real orange, not too sweet or chemicaly", ""),
 ("B", "Wellversed OSMO", "The Valencia Orange flavour tastes refreshing without being overly sweet, and I like that it has zero sugar.", ""),
 ("B", "sainebio Nano", "this electrolyte orange favor replaces lost minerals instantly without being overly sweet.", ""),
 ("B", "Diet Gear", "It tastes like medicine....", ""),
 ("B", "XLR8", "This Product smells very horrible when I mixed this Product with water take sip of XLR8 GREEN APPLE FLAVOUR instantly vomiting the taste like old oil", ""),
 ("B", "Glucon-D", "Very bad taste  , much sweeter", ""),
 ("B", "Fast&Up Reload", "It's good, it's sweet in taste but not perfect, i may order different flavour next time", ""),
 ("B", "Glucon-D", "Cost effective but taste is a bit artificial.", ""),
 ("B", "Glucon-D", "Very bad, it smells like cough syrup, whole day I vomitted after having it", ""),
 ("B", "sainebio Nano", "Decent stuff.....i didnt liked the taste not flavourful ......and contains sugar overall it is  just  decent ...i would prefer ors over this for rehydration", ""),
 # C. sugar and sweeteners
 ("C", "Glucon-D", "92gm added sugar in 100gm glucose is harmful for human body.", ""),
 ("C", "XLR8", "Waste of money product,its like sugar water", ""),
 ("C", "XLR8", "only sugar Added  no taste", ""),
 ("C", "Wild Buck isotonic", "electrolytes can properly hydrate in presence of sugar not artificial sweeteners,", ""),
 ("C", "Wellversed OSMO", "reduce muscle cramps during intense workouts without causing noticeable sugar spikes.", ""),
 ("C", "Glucon-D", "contains artificial colours and artificial flavours....does more harm than good....", ""),
 ("C", "Dr. Morepen", "without being overly sugary", ""),
 ("C", "Tang", "Fantastic product nice taste and chemical less", ""),
 # D. price and value
 ("D", "Diet Gear", "The price difference is negligible.", ""),
 ("D", "Tang", "But it is bit expensive price", ""),
 ("D", "PII", "Value for money good product", ""),
 ("D", "Dr. Morepen", "Reasonable price for what you get.", ""),
 ("D", "Dr. Morepen", "Best electral", ""),
 ("D", "Wild Buck isotonic", "All time good but price and platform fees are changing monthly", ""),
 # E. stomach and body reactions
 ("E", "Wellversed OSMO", "Its sodium levels are way too high, and it took me over 7 days just to get some relief.", ""),
 ("E", "Wellversed OSMO", "It is not Healthy first day when I use it my stomach have problem of Diarrhea", ""),
 ("E", "Wild Buck isotonic", "Very bad tast & acidity problem face", ""),
 ("E", "Dr. Morepen", "Doesn't feel heavy on the stomach which is a big plus for me.", ""),
 ("E", "Wellversed OSMO", "feels way lighter on the stomach than typical sports drinks.", ""),
 # F. mixing, sachet and pack format
 ("F", "Dr. Morepen", "Great taste and very easy to mix with water.", ""),
 ("F", "Glucon-D", "Small partical are deposited after mixing well", ""),
 ("F", "Wellversed OSMO", "The only improvement I'd suggest is making the sachet packets easier to open.", ""),
 ("F", "Diet Gear", "no need to carry big electrolyte sachets everywhere and worry about gaining moisture.", "T"),
 ("F", "Supply6", "Around 10 to 12 pouches had crystallised, even though they were inside a sealed container.", ""),
 ("F", "Glucon-D", "It has become hard. It tastes terrible.", ""),
 ("F", "Diet Gear", "Received it in a damp condition with the tabs stuck to each other.", ""),
 ("F", "sainebio Nano", "The sachets are individually packed making them easy to carry while travelling working or going to the gym regularly.", "T"),
 ("F", "Glucon-D", "Inner orange pkt are leaking and powder was spreading all over", ""),
 # G. availability, authenticity, expiry, delivery
 ("G", "Glucon-D", "When i ordered the expiry was 2027 but tge product is near by expiry . 6 month only", ""),
 ("G", "Glucon-D", "Expiry date is just near 1 months only do not buy this product waste of money", ""),
 ("G", "Glucon-D", "I think nimbu  flavour not real product  so don't buy this product.", ""),
 ("G", "Wellversed OSMO", "Delay delivery but product is best like product", ""),
 # H. repeat and routine
 ("H", "Diet Gear", "I've already re-ordered the combo pack", "T"),
 ("H", "Wellversed OSMO", "it's become a nice part of my daily routine, especially after workouts.", ""),
 ("H", "sainebio Nano", "I bought the larger pack because the individual sachets are convenient for everyday use at home and work.", "T"),
 ("H", "Diet Gear", "so I'll definitely buy it again.", ""),
 # I. efficacy doubts
 ("I", "Fast&Up Reload", "Don't show any effect on body main work it plays it that you doesn't need water again and again during workout", ""),
 ("I", "Fast&Up Reload", "Not effective for me i don't know about yours", ""),
 ("I", "MuscleBlaze Hydr8", "Very bad..No effect at all", ""),
]
THEMES = {"A": "Why people buy: the problem they are solving", "B": "Taste: liked and disliked", "C": "Sugar, sweeteners, 'chemical' concerns", "D": "Price and value",
          "E": "Stomach and body reactions", "F": "Mixing, sachet and pack format, pack condition", "G": "Availability, authenticity, expiry, delivery", "H": "Repeat and routine use", "I": "Efficacy doubts"}
out = []; n = 0; theme_counts = collections.Counter(); missing = []
sections = collections.OrderedDict((k, []) for k in THEMES)
used = set()
for th, fam, ex, flag in PICKS:
    hit = None
    for r in rows:
        if r["fam"] == fam and ex in r["text"] and id(r) not in used:
            hit = r; break
    if not hit:
        missing.append((th, fam, ex)); continue
    used.add(id(hit)); n += 1; theme_counts[th] += 1
    ru, ln = listing_info(hit["slug"])
    loc = ", ".join(x for x in [hit.get("city"), hit.get("state")] if x) or "location not shown"
    sections[th].append((n, ex, hit.get("rating"), loc, fam, hit.get("created"), ru, ln, flag))

# --- review-based stats from calc/review_themes_output.txt are quoted in REPORT section 6 ---
md = []
md.append("# Lavan: customer voice (verbatim)\n")
md.append("Date collected: 2026-11-29 | Researcher: Market Researcher | Method: customer-research skill, Mode 2 (mining public reviews) | File built by `calc/build_customer_voice.py`, which looks every excerpt up as an exact substring of the captured reviews (HTML entities such as `&quot;` decoded to the character; nothing else changed).\n")
md.append("## Read this first\n")
md.append(f"- **{n} verbatim excerpts** from **{len(rows):,} unique Flipkart reviews** across {len({r['fam'] for r in rows})} product families (captured 2026-11-29: negative-first, most-helpful and most-recent sorts, up to 12 pages each; variant listings share one review pool and are de-duplicated). Reviewer names were never stored. Location is the city and state Flipkart shows next to the review and tells us where buyers are.")
md.append("- **Sample caveats.** (1) Sort-biased: negative-first and helpful-first over-weight complaints and long reviews. (2) Glucon-D (sugar glucose powder, 564 of the unique reviews) and other non-electrolyte products dominate the count; they are in the sample because they are what buyers actually use in an Indian summer, but they are not our competitors on sugar-free claims. (3) Several 5-star reviews of Diet Gear and sainebio read as templated or near-duplicate (repeated phrases); they are marked **T** below and are not used as evidence of customer sentiment, only as examples of the language brands seed. (4) Flipkart reviewers skew to Tier 2 and 3 towns (see section 10 of the report); metro and urban-gym buyers may speak differently on Instagram or Reddit.")
md.append("- **Sources that could not be read:** Reddit (HTTP 403 to automated requests; the search tool returned no Reddit snippet), Quora, Amazon.in (bot check), Nykaa (403), HealthKart (403), Blinkit/Zepto/Instamart product pages (202/403), Instagram and YouTube (429 / not readable). **So there are no Reddit or Instagram quotes here**, and nothing about 'artificial sweeteners' in a sentence of its own is common in this corpus (10 of 1,427 reviews mention sweetener, artificial or chemical). The sweetener question needs primary interviews or a Reddit read by a human.")
md.append("- A review quoted here is the reviewer's own claim (for example about sodium or mouth ulcers); we have not verified any health statement and do not repeat any of them in our own marketing.\n")
md.append("## Source keys (Flipkart review pages; add `&sortOrder=NEGATIVE_FIRST`, `MOST_HELPFUL` or `MOST_RECENT&page=N` to reproduce)\n")
md.append("Each quote below carries its own review-page link and the number of ratings on that listing (O, 2026-11-29).\n")
md.append("## Theme counts of the selected excerpts\n")
md.append("| Theme | Excerpts |\n|---|---|")
for k, v in THEMES.items(): md.append(f"| {k}. {v} | {theme_counts[k]} |")
md.append("\nFor full-corpus keyword counts (n = 1,427), see `calc/review_themes_output.txt` and REPORT section 6.\n")
md.append("## Quotes\n")
md.append("Legend: **T** = reads as templated or near-duplicate, not used as evidence of sentiment. Stars are the reviewer's rating.\n")
for th, title in THEMES.items():
    md.append(f"### {th}. {title}\n")
    md.append("| # | Quote (verbatim excerpt) | Stars | Location | Product | Flag | Source (ratings on listing) |\n|---|---|---|---|---|---|---|")
    for (i, ex, rt, loc, fam, cr, ru, ln, flag) in sections[th]:
        q = ex.replace("|", "/").replace("\n", " ")
        md.append(f"| {i} | \"{q}\" | {rt} | {loc} | {fam} | {flag} | [{fam} reviews]({ru}) ({ln:,} ratings) |" if ln else f"| {i} | \"{q}\" | {rt} | {loc} | {fam} | {flag} | [{fam} reviews]({ru}) |")
    md.append("")
open(os.path.join(R, "customer-voice.md"), "w").write("\n".join(md))
print("quotes written:", n, "| missing:", len(missing))
for m in missing: print("MISSING", m)
