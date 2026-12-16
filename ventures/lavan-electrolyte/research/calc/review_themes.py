"""Lavan: Flipkart review corpus (captured 2026-11-29, reviewer names removed at capture time).
Counts keyword themes (approximate regex, sort-biased sample: negative-first + most-helpful + most-recent),
rating mix, reviewer states/cities, and repeat-purchase phrases. Run from research/:
  python3 -I calc/review_themes.py > calc/review_themes_output.txt"""
import glob, json, re, collections, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
files = sorted(glob.glob(os.path.join(R, "raw/flipkart/2026-11-29/reviews-*.json")))
corpus = {}      # (slug,key) -> review
for f in files:
    slug = os.path.basename(f)[len("reviews-"):-5]
    # Exclude listings that are not electrolyte/hydration products (captured by mistake: protein gainer, pre-workouts)
    if re.search(r"digezyme|weight-gainer|pre-workout", slug): continue
    for r in json.load(open(f)):
        # de-duplicate across variant listings that share one review pool (same title+text)
        k = ((r.get("title") or "").lower()[:60], (r.get("text") or "").lower()[:100])
        corpus[k] = dict(r, slug=slug)
rows = list(corpus.values())
print("Listings with reviews:", len(files), "| unique reviews:", len(rows))

# group listings into product families for the report
def fam(s):
    for key, name in [("glucon", "Glucon-D"), ("fast-up", "Fast&Up Reload"), ("wellversed", "Wellversed OSMO"), ("xlr8", "XLR8"), ("dr-morepen", "Dr. Morepen"),
                      ("pii", "PII"), ("supply6", "Supply6"), ("up-run", "UP&RUN"), ("hydrasalt", "Hydrasalt"), ("tang", "Tang"), ("electral", "Electral"),
                      ("enerzal", "Enerzal"), ("prolyte", "Prolyte"), ("muscleblaze", "MuscleBlaze"), ("diet-gear", "Diet Gear"), ("wild-buck", "Wild Buck"),
                      ("sainebio", "sainebio"), ("nutriburst", "Nutriburst")]:
        if key in s: return name
    return s[:20]
for r in rows: r["family"] = fam(r["slug"])
c = collections.Counter(r["family"] for r in rows); print("By family:", dict(c))
txt = lambda r: ((r.get("title") or "") + " || " + (r.get("text") or ""))
rate = collections.Counter(r.get("rating") for r in rows); print("Rating mix in sample:", dict(sorted(rate.items(), key=lambda x: (x[0] is None, x[0]))))

THEMES = {
 "Taste liked (good/nice/tasty/refreshing)": r"\b(tast(e|y|es)|flavou?r|refresh)\b.*\b(good|great|nice|best|love|amazing|awesome|yummy|delicious|refreshing|perfect)\b|\b(good|great|nice|best|love|amazing|awesome|yummy|delicious|refreshing)\b.*\b(tast(e|y|es)|flavou?r)\b",
 "Taste complaint (bad/salty/bitter/artificial/chemical/sweet)": r"(bad|worst|horrible|terrible|awful|bitter|salty|too sweet|artificial|chemical|aftertaste|after taste|medicine|medicinal|yuck|disgust|not (good|tasty|nice)).{0,40}(tast|flavou?r)|(tast|flavou?r).{0,40}(bad|worst|horrible|terrible|awful|bitter|salty|too sweet|artificial|chemical|aftertaste|medicine|medicinal|not (good|nice|great))|\b(bitter|aftertaste|after taste|chemical)\b",
 "Sugar / low-sugar / sugar-free mentioned": r"\bsugar|diabet|sugar.?free|zero sugar|no sugar|glucose|sweet(ness)?\b",
 "Artificial sweetener / chemical concern": r"artificial|sucralose|aspartame|sweetener|chemical|preservative|stevia|natural ingredient|clean",
 "Price / value / expensive / costly": r"\b(price|pricey|expensive|costly|cost|value for money|worth|cheap|affordable|overpriced|waste of money|discount|offer)\b",
 "Stomach / digestion / acidity / nausea / loose motion": r"stomach|digest|acid|gas|bloat|nause|vomit|loose motion|diarrh|upset|gut|burp|cramp",
 "Mixing / dissolving / clumps / fizz / effervescent": r"dissolv|mix(es|ing)?\b|clump|lump|stick|fizz|effervesc|foam|settle|sediment|stir|shaker|water.{0,20}(cold|warm)",
 "Pack/sachet size / quantity / empty / short": r"sachet.{0,30}(small|size|less|empty|tear|leak|open)|(small|tiny|less|empty|leak|damag).{0,25}sachet|quantity|tablet.{0,15}(broke|crumb|damag)|packag|leak|seal|crystal|hard(ened)?\b|moist",
 "Availability / delivery / late / out of stock / counterfeit/expiry": r"deliver|late|delay|stock|fake|duplicate|counterfeit|expir|exp\.? date|short expiry|seal(ed)? (broken|open)|damaged|not received|wrong (item|product|flavou?r)|original",
 "Works: energy / hydration / cramps / fatigue / summer / heat": r"energy|energi[sz]|hydrat|cramp|fatigue|tired|weak|heat|summer|sweat|dehydrat|stamina|recover|workout|gym|run(ning)?|cycl|trek|marathon",
 "Kids / family / elders / illness use": r"\bkid|child|son\b|daughter|baby|mother|father|mom\b|dad\b|elder|old (age|man|lady)|pregnan|fever|typhoid|diarrh|loose motion|vomit|illness|sick",
 "Repeat / reorder / regular use": r"again|repeat|re-?order|regular(ly)?|every ?day|daily|third time|3rd time|second time|2nd time|keep buying|will (buy|order)|bought (it )?(for|many|several)|always|habit|monthly|stock up",
}
def count(sub, label):
    n = len(sub); print(f"\n{label}: n={n}")
    for k, p in THEMES.items():
        m = sum(1 for r in sub if re.search(p, txt(r), re.I))
        print(f"  {k:<70s} {m:4d}  {100*m/max(n,1):5.1f}%")
low = [r for r in rows if (r.get("rating") or 0) <= 2]; hi = [r for r in rows if (r.get("rating") or 0) >= 4]
count(rows, "ALL unique reviews")
count(low, "1-2 star reviews")
count(hi, "4-5 star reviews")
for fam_name in ["Glucon-D", "Fast&Up Reload", "Wellversed OSMO", "XLR8"]:
    count([r for r in rows if r["family"] == fam_name], f"Family: {fam_name}")

print("\n== Reviewer states (all reviews with a location) ==")
st = collections.Counter(r.get("state") for r in rows if r.get("state")); tot = sum(st.values()); print("n with state:", tot)
for k, v in st.most_common(15): print(f"  {k:<22s} {v:4d} {100*v/tot:5.1f}%")
print("\n== Reviewer cities (top 20) ==")
ct = collections.Counter(r.get("city") for r in rows if r.get("city")); tc = sum(ct.values())
for k, v in ct.most_common(20): print(f"  {k:<22s} {v:4d} {100*v/tc:5.1f}%")
print("\n== Reviewer states, electrolyte-sachet/tablet brands only (excl. Glucon-D, Tang) ==")
sub = [r for r in rows if r["family"] not in ("Glucon-D", "Tang") and r.get("state")]
s2 = collections.Counter(r["state"] for r in sub); t2 = sum(s2.values()); print("n:", t2)
for k, v in s2.most_common(12): print(f"  {k:<22s} {v:4d} {100*v/t2:5.1f}%")
print("\nMetro cities share (Delhi/New Delhi, Mumbai, Bengaluru/Bangalore, Hyderabad, Chennai, Pune, Kolkata, Ahmedabad):")
metros = {"Delhi": r"delhi|noida|gurugram|gurgaon|ghaziabad|faridabad", "Mumbai": r"mumbai|thane|navi mumbai", "Bengaluru": r"bengaluru|bangalore", "Hyderabad": r"hyderabad|secunderabad", "Chennai": r"chennai", "Pune": r"\bpune", "Kolkata": r"kolkata", "Ahmedabad": r"ahmedabad"}
for m, p in metros.items():
    n = sum(1 for r in rows if r.get("city") and re.search(p, r["city"], re.I)); print(f"  {m:<10s} {n:4d} {100*n/tc:5.1f}% of located reviews")

print("\n== Metro clusters among reviewers of electrolyte-type brands only (excl. Glucon-D, Tang) ==")
el = [r for r in rows if r["family"] not in ("Glucon-D", "Tang") and r.get("city")]
print("n located:", len(el))
clusters = {"Delhi NCR (Delhi, Noida, Gurugram, Ghaziabad, Faridabad)": r"delhi|noida|gurugram|gurgaon|ghaziabad|faridabad|greater noida",
            "Mumbai MMR (Mumbai, Thane, Navi Mumbai, Kalyan, Vasai)": r"mumbai|thane|navi mumbai|kalyan|vasai|dombivli|bhiwandi",
            "Bengaluru": r"bengaluru|bangalore", "Hyderabad": r"hyderabad|secunderabad", "Chennai": r"chennai", "Pune": r"\bpune|pimpri",
            "Kolkata": r"kolkata|howrah", "Ahmedabad": r"ahmedabad", "Jaipur": r"jaipur", "Lucknow": r"lucknow", "Patna": r"patna"}
tot_in = 0
for k, p in clusters.items():
    n = sum(1 for r in el if re.search(p, r["city"], re.I)); tot_in += n
    print(f"  {k:<62s} {n:4d} {100*n/len(el):5.1f}%")
print(f"  Eleven named clusters together: {tot_in} = {100*tot_in/len(el):.1f}% of located electrolyte-brand reviewers")
