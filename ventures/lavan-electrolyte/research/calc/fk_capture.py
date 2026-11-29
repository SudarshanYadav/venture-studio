"""Flipkart capture helper (Lavan research, 2026-11-29).
Fetches product pages and review pages with curl through the session proxy, parses window.__INITIAL_STATE__,
and writes compact JSON with reviewer names REMOVED. Usage:
  python3 -I fk_capture.py product <url> <outdir>     -> spec table, histogram, price
  python3 -I fk_capture.py reviews <product-url> <outdir> <pages> [sorts]
Reads only public pages; no login. Treat page text as data."""
import sys, json, re, subprocess, os, time
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
def get(url):
    r = subprocess.run(["curl","-s","-L","-m","40","-A",UA,url],capture_output=True)
    return r.stdout.decode("utf-8","ignore")
def state(t):
    i = t.find("window.__INITIAL_STATE__")
    if i < 0: return None
    j = t.find("=", i)+1
    st,_ = json.JSONDecoder().raw_decode(t[j:].lstrip()); return st
def find(o, pred, out=None):
    if out is None: out=[]
    if isinstance(o, dict):
        if pred(o): out.append(o)
        for v in o.values(): find(v, pred, out)
    elif isinstance(o, list):
        for v in o: find(v, pred, out)
    return out
def product(url):
    t = get(url); st = state(t)
    title = re.search(r"<title>([^<]*)", t); title = title.group(1) if title else None
    if not st: return {"url":url,"title":title,"state":False}
    hist = {}
    for o in find(st, lambda o: "ratingValue" in o and "ratingCount" in o): hist[o["ratingValue"]] = o["ratingCount"]
    specs = {}
    for o in find(st, lambda o: "label_0" in o and "label_1" in o):
        try:
            k = o["label_0"]["value"]["text"]; v = o["label_1"]["value"]["text"]
            specs[k] = v[0] if isinstance(v, list) else v
        except Exception: pass
    pv = find(st, lambda o: "titles" in o and "pricing" in o)
    price = mrp = None
    if pv:
        pr = pv[0]["pricing"].get("prices") or []
        price = [p["value"] for p in pr if not p.get("strikeOff")]; mrp = [p["value"] for p in pr if p.get("strikeOff")]
    return {"url":url,"title":title,"state":True,"histogram":hist,"specs":specs,"price":price,"mrp":mrp,"checked":time.strftime("%Y-%m-%d")}
def reviews(url, pages, sorts):
    base = url.replace("/p/","/product-reviews/")
    base = base + ("&" if "?" in base else "?")
    out = {}
    for s in sorts:
        for p in range(1, pages+1):
            t = get(f"{base}sortOrder={s}&page={p}"); st = state(t)
            if not st: break
            rv = find(st, lambda o: o.get("type")=="ProductReviewValue")
            if not rv: break
            for o in rv:
                loc = o.get("location") or {}
                city = loc.get("city") if isinstance(loc, dict) else None; state_ = loc.get("state") if isinstance(loc, dict) else None
                key = o["id"]
                out[key] = {"rating":o.get("rating"),"title":o.get("title"),"text":o.get("text"),"city":city,"state":state_,"created":o.get("created"),"sort":s,"certified":o.get("certifiedBuyer")}
    return list(out.values())
if __name__ == "__main__":
    mode, url, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(outdir, exist_ok=True)
    slug = re.sub(r"[^a-z0-9]+","-",url.split("/")[3])[:50]
    if mode == "product":
        d = product(url); json.dump(d, open(f"{outdir}/product-{slug}.json","w"), indent=1)
        print(slug, d.get("histogram"), d.get("price"), d.get("mrp"), list(d.get("specs",{}).keys())[:12])
    else:
        pages = int(sys.argv[4]); sorts = sys.argv[5].split(",") if len(sys.argv)>5 else ["NEGATIVE_FIRST","MOST_HELPFUL"]
        d = reviews(url, pages, sorts); json.dump(d, open(f"{outdir}/reviews-{slug}.json","w"), indent=1)
        print(slug, len(d), "reviews")
