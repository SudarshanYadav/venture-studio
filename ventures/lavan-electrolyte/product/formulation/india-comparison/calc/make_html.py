import csv, os, html
here=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(os.path.join(here,"..","comparison.csv"),encoding="utf-8")))
def num(x):
    try: return float(x)
    except: return None
E=html.escape
OURS=[
 dict(id="A-LITE",brand="Option A-lite (ours, target)",product="stick, about 3.9 g",na=230,k=180,mg=30,ca=0,cl=325,zn=2.7,c=54,b12=1.7,sugar=0,price=None,cl_="ours"),
 dict(id="B",brand="Option B (ours, target)",product="stick, about 3.9 g",na=230,k=180,mg=30,ca=0,cl=325,zn=0,c=0,b12=0,sugar=0,price=None,cl_="ours"),
]
def vit(r,key):
    import re
    m=re.search(key,r["vitamins"]); 
    return float(m.group(1)) if m else None
import re
def zn(r):
    m=re.search(r"Zn ([\d.]+) mg",r["other_minerals"]); return float(m.group(1)) if m else None
def sugarnum(r):
    m=re.match(r"^\s*([\d.]+)",r["sugar_g"]); return float(m.group(1)) if m and r["sugar_g"][0].isdigit() else None
data=[]
for r in rows:
    data.append(dict(id=r["id"],brand=r["brand"],product=r["product"],na=num(r["na_mg"]),k=num(r["k_mg"]),mg=num(r["mg_mg"]),ca=num(r["ca_mg"]),cl=num(r["cl_mg"]),
      zn=zn(r),c=vit(r,r"C ([\d.]+) mg"),b12=vit(r,r"B12 ([\d.]+) ug"),sugar=sugarnum(r),price=num(r["price_low_inr"]),cl_="ref" if r["id"]=="REF-HUM" else "mkt",
      cluster=r["cluster"],mgpub=r["mg_published"],sweet=r["sweetener"],basis=r["na_basis"]))
allrows=OURS+data
cols=[("na","Sodium mg"),("k","Potassium mg"),("mg","Magnesium mg"),("ca","Calcium mg"),("cl","Chloride mg"),("zn","Zinc mg"),("c","Vit C mg"),("b12","B12 ug"),("sugar","Sugar g")]
# column max excluding the two ORS-glucose powders so they do not wash out the scale
cap={"na":600,"k":400,"mg":260,"ca":110,"cl":500,"zn":6,"c":120,"b12":2.5,"sugar":14}
def cell(r,k):
    v=r.get(k)
    if v is None: return '<td class="nd">n/p</td>'
    a=min(1,v/cap[k]) if cap[k] else 0
    txt=f"{v:g}"
    return f'<td style="background:rgba(36,99,92,{0.08+0.72*a:.2f});color:{"#fff" if a>0.55 else "#111"}">{txt}</td>'
trs=[]
for r in allrows:
    cls={"ours":"ours","ref":"ref"}.get(r["cl_"],"")
    trs.append(f'<tr class="{cls}"><th scope="row">{E(r["brand"])}<small>{E(r["product"])}</small></th>'+"".join(cell(r,k) for k,_ in cols)+f'<td class="num">{"" if r["price"] is None else f"{r["price"]:g}"}</td></tr>')
head="".join(f"<th>{E(n)}</th>" for _,n in cols)
# scatter: price vs sodium for rows with both (exclude Humantra price? include as ref)
pts=[r for r in data if r["na"] and r["price"] and r["id"] not in("EKI",)]
W,H,L,B,T,Rr=720,420,64,50,20,24
xmax,ymax=130,1900
sx=lambda x:L+(W-L-Rr)*x/xmax
sy=lambda y:H-B-(H-B-T)*y/ymax
svg=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Sodium per serving against price per serving">']
for yy in range(0,1901,500):
    svg.append(f'<line x1="{L}" x2="{W-Rr}" y1="{sy(yy):.0f}" y2="{sy(yy):.0f}" stroke="#ddd"/><text x="{L-8}" y="{sy(yy)+4:.0f}" text-anchor="end" font-size="13">{yy}</text>')
for xx in range(0,131,25):
    svg.append(f'<text x="{sx(xx):.0f}" y="{H-B+20}" text-anchor="middle" font-size="13">{xx}</text>')
svg.append(f'<text x="{(L+W-Rr)/2:.0f}" y="{H-8}" text-anchor="middle" font-size="14">Price per serving, Rs (incl. tax, lowest listed)</text>')
svg.append(f'<text transform="rotate(-90)" x="{-(H-B+T)/2:.0f}" y="16" text-anchor="middle" font-size="14">Sodium per serving, mg</text>')
lab={"HYD":"HydraSalt","FU-TAB":"Fast&amp;Up tab","S6":"Supply6","ELE":"Electral (ORS)","ENZ":"Enerzal","ORS":"ORSL RTD","REF-HUM":"Humantra (ref)"}
off={"HYD":(8,-8),"FU-TAB":(10,34),"S6":(8,-8),"ELE":(-10,-12),"ENZ":(-10,-12),"ORS":(10,30),"REF-HUM":(-6,-36)}
for r in pts:
    c="#b3261e" if r["id"]=="REF-HUM" else "#24635c"
    x,y=sx(r["price"]),sy(r["na"]); dx,dy=off.get(r["id"],(8,-8))
    anchor="end" if dx<0 else "start"
    svg.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="{c}"/><text x="{x+dx:.0f}" y="{y+dy:.0f}" font-size="13" text-anchor="{anchor}">{lab.get(r["id"],r["brand"])} {r["na"]:g}</text>')
# our band: sodium 200-260, price unset by us -> draw horizontal band only
svg.append(f'<rect x="{L}" y="{sy(260):.0f}" width="{W-L-Rr}" height="{sy(200)-sy(260):.0f}" fill="#e0a800" opacity=".35"/><text x="{L+6}" y="{sy(260)-52:.0f}" font-size="13" fill="#7a5a00">yellow band = our target sodium, 200 to 260 mg (no price shown: founder sets it)</text>')
svg.append("</svg>")
# price strip
sticks=sorted([(r["price"],r["brand"]+" "+r["product"]) for r in data if r["price"] and r["cl_"]=="mkt" and "ORS-style" not in r["cluster"] and "RTD" not in r["cluster"]])
mx=max(p for p,_ in sticks)
bars="".join(f'<div class="bar"><span class="bl">{E(n)}</span><span class="bt"><i style="width:{p/mx*100:.0f}%"></i></span><b>{p:g}</b></div>' for p,n in sticks)
page=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>India electrolyte mix formulations: comparison (internal)</title>
<style>
:root{{--ink:#111;--g:#24635c;--y:#e0a800;--r:#b3261e;--bg:#fbfaf6}}
*{{box-sizing:border-box}}body{{margin:0;font:18px/1.5 system-ui,Segoe UI,Roboto,sans-serif;color:var(--ink);background:var(--bg)}}
main{{max-width:1180px;margin:0 auto;padding:28px 20px 60px}}h1{{font-size:34px;line-height:1.15;margin:0 0 6px}}h2{{font-size:25px;margin:44px 0 8px}}
p.sub{{color:#444;margin:0 0 18px}}.note{{background:#fff;border-left:5px solid var(--y);padding:12px 16px;margin:16px 0;font-size:16px}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;margin:22px 0}}.tile{{background:#fff;border:1px solid #ddd;border-radius:8px;padding:14px 16px}}.tile b{{font-size:38px;display:block;color:var(--g);line-height:1.1}}
.scroll{{overflow-x:auto;border:1px solid #ddd;background:#fff}}table{{border-collapse:collapse;width:100%;min-width:900px;font-size:16px}}th,td{{padding:7px 9px;border-bottom:1px solid #eee;text-align:right}}
thead th{{background:#f1efe8;position:sticky;top:0;font-size:14px}}tbody th{{text-align:left;font-weight:600;min-width:230px;position:sticky;left:0;background:#fff}}tbody th small{{display:block;font-weight:400;color:#555;font-size:13px}}
td.nd{{color:#999;background:repeating-linear-gradient(45deg,#f4f4f4,#f4f4f4 5px,#eaeaea 5px,#eaeaea 10px);font-size:13px;text-align:center}}
tr.ours th,tr.ours td{{outline:0}}tr.ours th{{background:#fff3c4}}tr.ours td{{box-shadow:inset 0 3px 0 var(--y),inset 0 -3px 0 var(--y)}}tr.ref th{{background:#fde4e1}}tr.ref td{{box-shadow:inset 0 2px 0 var(--r),inset 0 -2px 0 var(--r)}}
svg{{width:100%;height:auto;background:#fff;border:1px solid #ddd}}.bar{{display:grid;grid-template-columns:minmax(150px,38%) 1fr 48px;gap:8px;align-items:center;margin:4px 0;font-size:15px}}.bt{{background:#eee;height:16px;display:block}}.bt i{{display:block;height:16px;background:var(--g)}}.bl{{text-align:right}}
ul li{{margin:6px 0}}.legend{{font-size:14px;color:#444;margin:8px 0}}footer{{margin-top:40px;font-size:14px;color:#555}}
@media(max-width:600px){{body{{font-size:17px}}h1{{font-size:28px}}.bar{{grid-template-columns:1fr 1fr 44px}}.bl{{text-align:left}}}}
</style></head><body><main>
<h1>What is in the electrolyte mixes sold in India</h1>
<p class="sub">Internal desk comparison, 2026-12-09. Formulation facts only. Competitor prices are theirs; ours is the founder's call.</p>
<div class="tiles">
<div class="tile"><b>3 of 13</b>daily stick, tablet or tub products print sodium and potassium in mg on the page we opened</div>
<div class="tile"><b>180 to 315 mg</b>sodium per serving among those that do (Fast&amp;Up tablet, Humantra ref 231, Supply6, HydraSalt 305)</div>
<div class="tile"><b>0 of 13</b>daily stick, tablet or tub pages print the FSSAI category name; 4 print "not for medicinal use"</div>
<div class="tile"><b>0</b>erythritol seen on any India label page; stevia on 7, INS 955 on 3</div>
</div>
<div class="note">Reading the grey cells: "n/p" means the page we opened did not publish the number. It is not zero. Panels printed only on pack images were not visible to this text-only fetch, so some may exist on the pack.</div>
<h2>Formulation heat table (per serving)</h2>
<p class="legend">Darker green means more of that nutrient, scaled per column (scale caps: Na 600, K 400, Mg 260, Ca 110, Cl 500, Zn 6, C 120, B12 2.5, sugar 14). The ORS-style glucose powders (about 1,700 mg sodium) are left out of the table, see the report. Yellow rows are our two options; the red row is the Humantra reference panel (not sold in India).</p>
<div class="scroll"><table><thead><tr><th>Product</th>{head}<th>Price Rs / serving</th></tr></thead><tbody>
{"".join(t for r,t in zip(allrows,trs) if r["id"] not in ("ELE","EKI","LIV"))}
</tbody></table></div>
<h2>Sodium against price</h2>
<div class="scroll"><div style="min-width:640px">{"".join(svg)}</div></div>
<p class="legend">Only products with a sodium figure and a price. Sodium for Supply6 and Electral is computed from salt weights (see calc). ORSL is a 200 ml ready-to-drink via a third-party table. Electral is a medicinal oral rehydration salt, shown as a status-quo marker only.</p>
<h2>Price per serving, daily sticks, sachets and tablets (Rs, lowest listed, incl. tax)</h2>
{bars}
<h2>What the pattern says</h2>
<ul>
<li><b>Sodium sits in a narrow band.</b> The daily products that print it: 180 (tablet), 305 (HydraSalt), 315 (Supply6, computed). Our 230 target is inside that band; the Humantra panel is 231.</li>
<li><b>Magnesium is all over the place.</b> 20, 26, 30 (ours), 60, 250 mg. HydraSalt's 250 mg is an outlier.</li>
<li><b>Vitamins are common.</b> 11 of 18 India rows list vitamins, mostly at about one Indian daily value (vitamin C 65, B12 2.2, B6 1.9). Humantra's B12 of 130 ug is not copyable.</li>
<li><b>Most Indian pages hide the numbers.</b> A printed per-stick mg panel is rare. It is a formulation-transparency gap, not a claim.</li>
<li><b>No observed daily stick between about Rs 50 and Rs 95 per serving.</b> Liquid I.V. is the only one above Rs 50.</li>
</ul>
<footer>Source and confidence for every cell: comparison.csv and comparison.md. Not legal or food-law advice: verify with a professional before launch. No product images or logos are used; names are text only.</footer>
</main></body></html>"""
open(os.path.join(here,"..","comparison.html"),"w",encoding="utf-8").write(page)
print("ok",len(page))
