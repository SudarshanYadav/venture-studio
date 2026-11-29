"""Checks that every player link in REPORT section 4 opens (HTTP status via curl through the session proxy). Date-stamps the result.
Run: python3 -I calc/link_check.py > calc/link_check_output.txt"""
import subprocess, time, re
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
LINKS = {
 "Fast&Up Reload sticks (brand, opened 200 earlier today)": "https://in.fastandup.com/products/reload-instant-hydration-kiwi-berry",
 "Fast&Up Reload tablets (Flipkart, 2,245 ratings)": "https://www.flipkart.com/fast-up-reload-low-sugar-hydration-drink-5-essential-electrolytes-berry-flavor-drink/p/itmc7299a48ac131?pid=ESRGKNFJA3HHMHGZ",
 "Wellversed OSMO 30 sachets (brand)": "https://wellversed.in/products/osmo-electrolyte-sachets-30-servings-lemon-lime",
 "Wellversed OSMO jar (Flipkart)": "https://www.flipkart.com/wellversed-osmo-electrolyte-blend-taurine-vitamins-cramp-relief-rapid-hydration-drink/p/itm814327bb26541?pid=ESRHZ928GG8RC8JG",
 "Hydrasalt (brand)": "https://www.wellbeingnutrition.com/products/hydrasalt-electrolyte-drink",
 "UP&RUN Advance (brand)": "https://upandrun.in/products/mangosteen-salt",
 "Unived Daily Hydration (brand)": "https://unived.com/products/daily-hydration",
 "Supply6 Salts (Flipkart)": "https://www.flipkart.com/supply6-salts-hydration-drink/p/itm4ca1ae0ae3ae8?pid=ESRHEXD2Z8DEZZYZ",
 "PII Electrolyte (Flipkart)": "https://www.flipkart.com/pii-electrolyte-drink-mix-powder-daily-hydration-mineral-energy/p/itm9201db2b178d6?pid=ESRHKWZHGVWX6AEP",
 "Dr. Morepen Hydrolyte (Flipkart)": "https://www.flipkart.com/dr-morepen-hydration-drink-mix-electrolytes-vitamins/p/itmda79d1893f70b?pid=ESRHKNSXTVEQMGGU",
 "Glucon-D Tangy Orange (Flipkart)": "https://www.flipkart.com/glucon-d-tangy-orange-3-benefits-energy-recovery-immunity-refill-sports-drink/p/itm1e149c15d79e2?pid=ESREUC2GTSDA3E7K",
 "Electral (1mg)": "https://www.1mg.com/otc/electral-powder-ors-for-replenishing-body-fluids-electrolytes-flavour-orange-otc422026",
 "Enerzal 10 x 10 g (Flipkart)": "https://www.flipkart.com/enerzal-100g-x-10pcs-energy-drink/p/itm3ab46f697d5ed?pid=ESRHNZWZFSTYK3NZ",
 "Cipla Prolyte ORS (Flipkart)": "https://www.flipkart.com/cipla-prolyte-ors-orange-flavor-powder-pack-40-21g-each-energy-drink/p/itmc3ff8d8890459?pid=ESRHNBHHDWUBBZZ8",
 "Tang Mango (Flipkart)": "https://www.flipkart.com/tang-drink-powder-nutrition/p/itm7408fc6e56e78?pid=ESRFP4SQTMTYMM26",
 "XLR8 (Flipkart)": "https://www.flipkart.com/xlr8-electrolytes-glucose-rehydration-instant-energy-powder-hydration-drink/p/itm9bac68fdca883?pid=ESRG26RWF98UHWMW",
 "MuscleBlaze Hydr8 (Flipkart)": "https://www.flipkart.com/muscleblaze-sports-hydr8-effervescent-rehydration-formula-electrolytes-hydration-drink/p/itmadb6a215fd66c?pid=ESRGZSFHZAZFFUZX",
 "Diet Gear (Flipkart)": "https://www.flipkart.com/diet-gear-electrolytes-effervescent-zero-sugar-caffeine-pre-post-workout-energy-hydration-drink/p/itm235bb4a625a0d?pid=ESRHDU8HRWVQGJMT",
 "sainebio Nano (Flipkart)": "https://www.flipkart.com/sainebio-nano-electrolyte-powder-mix-flavour-18-sachet-each/p/itmb45ae18017cef?pid=VSLHFUHPA7WF2GQC",
 "Nutriburst Advanced (Flipkart)": "https://www.flipkart.com/nutriburst-advanced-hydration-energy-electrolyte-drink-mix-9-vitamins-minerals/p/itm70260ab673601?pid=VSLHQGVXJFDDZHWZ",
 "What's Up Wellness (Flipkart)": "https://www.flipkart.com/what-s-up-wellness-daily-electrolytes-punchy-lime-flavour-zero-added-sugar-45-sachets/p/itma58219906c368?pid=VSLHNKTJY5ZNUYVE",
 "Liquid I.V. (US brand site)": "https://www.liquid-iv.com/products/lemon-lime-hydration-multiplier-multiserve",
 "Wellcore Electrolytes (Wellversed, brand)": "https://wellversed.in/products/wellcore-electrolytes-unflavoured-200gm",
 "Gatorade powder (BigBasket, snippet only)": "https://www.bigbasket.com/pb/gatorade/sports-energy-drinks/?nc=ct-fa",
 "ORS ban coverage (Delhi HC order text)": "https://delhihighcourt.nic.in/app/showFileJudgment/58731102025CW163032025_193432.txt",
}
print("Link check run", time.strftime("%Y-%m-%d"), "(GET via curl, browser UA, follow redirects)")
for n, u in LINKS.items():
    r = subprocess.run(["curl","-s","-L","--compressed","-m","40","-A",UA,"-o","/tmp/_lc.html","-w","%{http_code} %{size_download}",u],capture_output=True).stdout.decode()
    t = open("/tmp/_lc.html", errors="ignore").read(); m = re.search(r"<title>([^<]{0,90})", t)
    print(f"{r:<14s} | {n:<48s} | {(m.group(1) if m else '')[:70]} | {u}")
