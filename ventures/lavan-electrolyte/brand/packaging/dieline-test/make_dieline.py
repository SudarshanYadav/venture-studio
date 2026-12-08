"""Straight-tuck-end (STE) carton dieline generator. Own code, uses only reportlab (BSD) for PDF; SVG is plain text.
Usage: python3 -I make_dieline.py OUT_DIR
Carton: W=81 (front) x H=114 x D=66 mm (Lavan 30-stick box, packaging-formats.md section 00).
ILLUSTRATIVE: no board-caliper allowance applied; the printer's own dieline always governs."""
import sys, os
W, H, D = 81.0, 114.0, 66.0
GLUE, DUST, TUCK = 15.0, 33.0, 62.0
BLEED, SAFE = 3.0, 4.0
M = 22.0  # page margin
x0 = M; x1 = x0 + GLUE; x2 = x1 + D; x3 = x2 + W; x4 = x3 + D; x5 = x4 + W
yb0 = M + 12 + TUCK + 2; yb1 = yb0 + H            # body top, bottom
PW = x5 + M; PH = yb1 + TUCK + 2 + M + 62        # extra room at bottom for notes
cuts, creases, bleeds, safes, texts, hatch = [], [], [], [], [], []

def L(lst, a, b): lst.append((a, b))
def poly(lst, pts):
    for a, b in zip(pts, pts[1:]): L(lst, a, b)

def dust(xa, xb, yc, d, il, ir):
    poly(cuts, [(xa+il, yc), (xa+il+2, yc+d*(DUST-5)), (xa+il+6, yc+d*DUST), (xb-ir-6, yc+d*DUST), (xb-ir-2, yc+d*(DUST-5)), (xb-ir, yc)])
    L(creases, (xa+il, yc), (xb-ir, yc))
def tuck(xa, xb, yc, d):
    a, b = xa + 0.5, xb - 1.5
    poly(cuts, [(a, yc), (a, yc+d*(TUCK-6)), (a+6, yc+d*TUCK), (b-6, yc+d*TUCK), (b, yc+d*(TUCK-6)), (b, yc)])
    L(creases, (a, yc), (b, yc))
    L(creases, (a+1, yc+d*(TUCK-14)), (b-1, yc+d*(TUCK-14)))  # tuck-in crease

for yc, d in ((yb0, -1), (yb1, 1)):
    dust(x1, x2, yc, d, 0, 2); dust(x3, x4, yc, d, 2, 0); tuck(x4, x5, yc, d)
    L(cuts, (x2-2, yc), (x3+2, yc)); L(cuts, (x4-2, yc), (x4+0.5, yc)); L(cuts, (x5-1.5, yc), (x5, yc))
L(cuts, (x5, yb0), (x5, yb1))
# glue flap
poly(cuts, [(x1, yb0+3), (x0+2, yb0+12), (x0+2, yb1-12), (x1, yb1-3)])
L(cuts, (x1, yb0), (x1, yb0+3)); L(cuts, (x1, yb1-3), (x1, yb1))
for x in (x1, x2, x3, x4): L(creases, (x, yb0), (x, yb1))
hatch.append((x0+2, yb0+12, x1, yb1-12))
# bleed (3 mm) on free printed edges and safe zones
L(bleeds, (x2, yb0-BLEED), (x3, yb0-BLEED)); L(bleeds, (x2, yb1+BLEED), (x3, yb1+BLEED))
L(bleeds, (x5+BLEED, yb0), (x5+BLEED, yb1))
for xa, xb in ((x1, x2), (x2, x3), (x3, x4), (x4, x5)):
    safes.append((xa+SAFE, yb0+SAFE, xb-SAFE, yb1-SAFE))
mx = lambda a, b: (a + b) / 2
texts += [
 (mx(x2, x3), mx(yb0, yb1)-4, "FRONT (PDP)", 5, "m"), (mx(x2, x3), mx(yb0, yb1)+3, f"{W:g} x {H:g} mm", 3.6, "m"),
 (mx(x4, x5), mx(yb0, yb1)-4, "BACK", 5, "m"), (mx(x4, x5), mx(yb0, yb1)+3, f"{W:g} x {H:g} mm: FSSAI label panel", 3.4, "m"),
 (mx(x1, x2), mx(yb0, yb1)-4, "SIDE L", 5, "m"), (mx(x1, x2), mx(yb0, yb1)+3, f"{D:g} x {H:g} mm", 3.6, "m"),
 (mx(x3, x4), mx(yb0, yb1)-4, "SIDE R", 5, "m"), (mx(x3, x4), mx(yb0, yb1)+3, f"{D:g} x {H:g} mm", 3.6, "m"),
 (mx(x0+2, x1)-0.5, mx(yb0, yb1), "GLUE 15 mm: no ink, no varnish", 3.2, "v"),
 (mx(x4, x5), yb0-TUCK/2, "TUCK FLAP (top)", 3.8, "m"), (mx(x4, x5), yb0-TUCK/2+5, f"{W-2:g} x {TUCK:g} mm, tuck-in crease 14 mm", 3.2, "m"),
 (mx(x4, x5), yb1+TUCK/2, "TUCK FLAP (bottom)", 3.8, "m"),
 (mx(x1, x2), yb0-DUST/2, "DUST FLAP", 3.4, "m"), (mx(x3, x4), yb0-DUST/2, "DUST FLAP", 3.4, "m"),
 (mx(x1, x2), yb1+DUST/2, "DUST FLAP", 3.4, "m"), (mx(x3, x4), yb1+DUST/2, "DUST FLAP", 3.4, "m"),
 (M, M-6, "LAVAN (placeholder) 30-stick carton: straight tuck end dieline, TEST OUTPUT", 4.6, "l"),
 (M, M-1.5, f"Units mm. Finished {W:g} W x {H:g} H x {D:g} D. ILLUSTRATIVE, not a printer's template; no board-caliper allowance applied. Generated 2026-12-08.", 3.0, "l"),
]
ny = yb1 + TUCK + 12
notes = [
 "Legend:  red solid = cut   |   blue dashed = crease/score   |   orange dashed = 3 mm bleed (free edges shown)   |   magenta dashed = 4 mm safe zone",
 "Assumptions to confirm with the printer: board 350 gsm, about 0.45 mm caliper (outside size here; inside size is about 0.9 mm smaller per axis);",
 "  81 x 66 base holds 2 columns x 15 sticks (32 x 108 mm flat stick, packaging-formats.md section 00); dust flap and tuck sizes are typical, not tested.",
 "Blind emboss (ring) and flavour colour: see finishes spec, not drawn here. Tuck-in crease 14 mm from tuck edge; 2 mm relief slits at flap corners.",
 "Grain direction: along the 114 mm height (to confirm). Barcode and FSSAI mark stay inside the safe zone and off creases.",
]
for i, t in enumerate(notes): texts.append((M, ny + i*5.2, t, 3.0, "l"))
COL = dict(cut="#d1003f", crease="#0057d8", bleed="#f08a00", safe="#c026d3", glue="#999999", txt="#222222")

def svg(path):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW}mm" height="{PH}mm" viewBox="0 0 {PW} {PH}" font-family="Helvetica, Arial, sans-serif">',
         f'<rect width="{PW}" height="{PH}" fill="#fff"/>',
         '<defs><pattern id="h" width="2.5" height="2.5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="2.5" stroke="#999" stroke-width="0.3"/></pattern></defs>']
    for (a, b, c, d) in hatch: o.append(f'<polygon points="{a},{b} {a},{d} {c},{d} {c},{b}" fill="url(#h)"/>')
    for (a, b, c, d) in safes: o.append(f'<rect x="{a}" y="{b}" width="{c-a}" height="{d-b}" fill="none" stroke="{COL["safe"]}" stroke-width="0.3" stroke-dasharray="1.5 1"/>')
    for lst, k, dash in ((bleeds, "bleed", "2 1.2"), (creases, "crease", "2.5 1.2"), (cuts, "cut", "")):
        g = f'<g stroke="{COL[k]}" stroke-width="0.5" fill="none"' + (f' stroke-dasharray="{dash}"' if dash else '') + ' stroke-linecap="round">'
        o.append(g + "".join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>' for a, b in lst) + "</g>")
    for (x, y, t, s, m) in texts:
        anc = {"m": "middle", "l": "start", "v": "middle"}[m]
        tr = f' transform="rotate(-90 {x} {y})"' if m == "v" else ""
        t = t.replace("&", "&amp;")
        o.append(f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{anc}" fill="{COL["txt"]}"{tr}>{t}</text>')
    o.append("</svg>"); open(path, "w").write("\n".join(o))

def pdf(path):
    from reportlab.pdfgen import canvas
    from reportlab.lib.units import mm
    from reportlab.lib.colors import HexColor
    c = canvas.Canvas(path, pagesize=(PW*mm, PH*mm)); c.setTitle("Lavan 30-stick carton dieline (test)")
    Y = lambda y: (PH - y) * mm
    for (a, b, cc, d) in safes:
        c.setStrokeColor(HexColor(COL["safe"])); c.setLineWidth(0.3); c.setDash(1.5*mm*0.8, 1*mm*0.8); c.rect(a*mm, Y(d), (cc-a)*mm, (d-b)*mm)
    c.setDash(); c.setStrokeColor(HexColor("#999999")); c.setLineWidth(0.25)
    for (a, b, cc, d) in hatch:
        c.saveState(); p = c.beginPath(); p.rect(a*mm, Y(d), (cc-a)*mm, (d-b)*mm); c.clipPath(p, stroke=0)
        k = -(d-b)
        while k < (cc-a): c.line((a+k)*mm, Y(d), (a+k+(d-b))*mm, Y(b)); k += 2.5
        c.restoreState()
    for lst, k, dash in ((bleeds, "bleed", (2, 1.2)), (creases, "crease", (2.5, 1.2)), (cuts, "cut", None)):
        c.setStrokeColor(HexColor(COL[k])); c.setLineWidth(0.5*0.7); c.setDash(*[v*mm for v in dash]) if dash else c.setDash()
        for a, b in lst: c.line(a[0]*mm, Y(a[1]), b[0]*mm, Y(b[1]))
    c.setDash(); c.setFillColor(HexColor(COL["txt"]))
    for (x, y, t, s, m) in texts:
        c.setFont("Helvetica", s*mm*0.9); 
        if m == "v":
            c.saveState(); c.translate(x*mm, Y(y)); c.rotate(90); c.drawCentredString(0, 0, t); c.restoreState()
        elif m == "m": c.drawCentredString(x*mm, Y(y), t)
        else: c.drawString(x*mm, Y(y), t)
    c.save()

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    svg(os.path.join(out, "lavan-30stick-STE-81x114x66.svg")); pdf(os.path.join(out, "lavan-30stick-STE-81x114x66.pdf"))
    print("page mm", PW, PH)
