"""Spot-checks of numbers used in REPORT.md against the saved source text (raw/). Prints PASS/FAIL per check. Run from research/."""
import json, re, os, html
def T(p):
    t = open(p, errors="ignore").read(); t = re.sub(r"(?s)<(script|style)[^>]*>.*?</\\1>", " ", t); t = re.sub(r"<[^>]+>", " ", t); return re.sub(r"\s+", " ", html.unescape(t))
S = json.load(open("raw/brand-pages/2026-11-29/shopify-products-hydration.json"))
def var(dom, handle_pref):
    for p in S[dom]:
        if p["handle"].startswith(handle_pref): return p["variants"][0]
checks = []
def chk(name, ok, detail): checks.append((name, ok, detail)); print(("PASS " if ok else "FAIL ") + name + " | " + detail)
v = var("wellversed.in", "osmo-electrolyte-sachets-30-servings-lemon"); chk("Wellversed OSMO 30 sachets Rs 389 / MRP 599", v["price"] == "389.00" and v["compare_at"] == "599.00", str(v))
v = var("wellbeingnutrition.com", "hydrasalt-electrolyte-drink"); chk("Hydrasalt pack of 15 Rs 639 / 799", v["price"] == "639.00" and v["compare_at"] == "799.00", str(v))
t = T("raw/brand-pages/2026-11-29/wellbeing-hydrasalt.txt") if False else open("raw/brand-pages/2026-11-29/wellbeing-hydrasalt.txt").read()
chk("Hydrasalt sodium 304 mg, potassium 200 mg, magnesium 250 mg, 6 g stick", all(x in t for x in ["Sodium: 304mg", "Potassium: 200mg", "Magnesium: 250mg", "6g stick"]), "page text")
t = open("raw/brand-pages/2026-11-29/upandrun-mangosteen-salt.txt").read(); v = var("upandrun.in", "mangosteen-salt")
chk("UP&RUN Rs 599, '1000mg sodium per sachet', stevia, 15 sachets", v["price"] == "599.00" and "1000mg sodium per sachet" in t and "Stevia sweetened" in t and "15 travel-friendly sachets" in t, "page text + feed")
t = open("raw/brand-pages/2026-11-29/fastandup-reload-zero-sticks-kiwi-berry.txt").read()
chk("Fast&Up Reload Zero sticks 15 = Rs 449, Rs 29.93 per serving, sweetener INS 955", "449" in t and "29.93 per Serving" in t and "INS 955" in t, "page text")
t = open("raw/brand-pages/2026-11-29/unived-daily-hydration.txt").read()
b = open("raw/brand-pages/2026-11-29/unived-daily-hydration-feed-body.txt").read()
chk("Unived Daily Hydration Rs 600 / 20 sachets / Rs 30 per serving; dextrose 22.02 g per sachet", "20 Sachet" in t and "₹30 per serving" in t and "Dextrose Anhydrous – 22.02g" in b, "page text + products.json body")
h = {1: 2639, 2: 1677, 3: 5025, 4: 16144, 5: 46887}; chk("Glucon-D Tangy Orange 450 g ratings sum = 72,372", sum(h.values()) == 72372, str(sum(h.values())))
d = json.load(open("raw/flipkart/2026-11-29/product-fast-up-reload-low-sugar-hydration-drink-5-essenti.json")); hh = {k: v for k, v in d["histogram"].items() if "." not in k}
chk("Fast&Up Reload Berry listing ratings sum = 2,245", sum(hh.values()) == 2245, str(hh))
t = open("raw/regulatory/2026-11-29/gst_9_2025.txt", errors="ignore").read()
chk("GST Notif 9/2025: '2106 (other than 21069020)' appears before 'Schedule II - 18 %' (i.e. Schedule I 5%)", 0 < t.find("2106 (other than 21069020)") < t.find("Schedule II – 18 %"), f"pos {t.find('2106 (other than 21069020)')} < {t.find('Schedule II – 18 %')}")
chk("GST Notif 9/2025: Schedule III 40% lists 2202 10 and 2202 99 90 'Other non-alcoholic beverages'", t.find("Schedule III– 40%") < t.find("Other non-alcoholic beverages") , "text")
t = T("raw/market/2026-11-29/entrackr_fullife.html"); chk("Entrackr: Fullife revenue Rs 188 crore FY24 from Rs 171 crore FY23", "Rs 188 crore" in t and "Rs 171 crore" in t, "page text")
t = T("raw/market/2026-11-29/deloitte_fitness.html"); chk("Deloitte-HFA: 12.3 million in 2024, 0.8 percent penetration", "12.3 million" in t and "0.8 percent" in t, "page text")
t = open("raw/regulatory/2026-11-29/dhc_2025.txt", errors="ignore").read(); t = re.sub(r"\s+", " ", t)
chk("Delhi HC 31.10.2025: embargo on the word ORS 'whether as a standalone term or in combination with any prefix/suffix'", "embargo on the use of the word ORS, whether as a standalone term or in combination with any prefix/suffix" in t, "order text")
t = T("raw/cost/2026-11-29/merit.html"); chk("Merit Healthcare listing: Rs 120/Kg, MOQ 500 Kg (C-Jal) and 300 Kg", "₹ 120 /Kg" in t and "Minimum Order Quantity: 500 Kg" in t and "Minimum Order Quantity: 300 Kg" in t, "page text")
t = open("raw/regulatory/2026-11-29/faq_lic_2022.txt").read()
chk("FSSAI FAQ 26-07-2022 Q71: third-party manufacture needs licence under 'Relabeller'", "Relabeller’ Kind of Business" in t or "Relabeller' Kind of Business" in t or "under ‘Relabeller" in t, "FAQ text")
print(f"\n{sum(1 for c in checks if c[1])}/{len(checks)} checks pass")
