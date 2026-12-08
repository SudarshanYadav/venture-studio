"""Pack A "Quiet Ledger", layout-matched to the observed Humantra carton front, filled with our identity.
INTERNAL CONCEPT. Dummy label values from product/label-draft.md. Name "maximus" is an uncleared placeholder.

Usage: python pack_a_art.py <fonts_dir> <out_dir>
  fonts_dir: Bricolage-var.ttf, InstrumentSans-400.ttf, InstrumentSans-500.ttf (OFL, from brand/round-6/round-6.html)
Everything swappable (name, colours, sizes, label text) lives in art/renders/scripts/brand_config.py.
Outputs per flavour tag: a_<tag>_{front,back,sideL,sideR,top,bottom,lid_in,tuck,card_front,card_back,stick_front,stick_back}.png,
plus a_front_height.png (emboss + perforation), a_stick_height.png, a_dieline_<tag>.png, a_flats_<tag>.png.
Zone positions (fractions of the front height) are measured from the internal Humantra capture (see layout-match.md).
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '../../renders/scripts')))
import brand_config as B

FONTS, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
P = B.PACK_A
W, H, D = P['W'], P['H'], P['D']
PXMM = 20          # print texture resolution, px per mm (~508 dpi)
SS = 2             # supersample

# ---- layout zones, fractions of front height, measured on the Humantra capture (layout-match.md, rows M3-M9)
Z = dict(perf=0.506, tab_d=0.20, mark_base=0.645, desc_base=0.69, chip_top=0.73, chip_bot=0.78,
         l1=0.835, l2=0.862, net=0.915, col_x0=0.08, col_x1=0.135)

def hexrgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def tag(n): return n.replace(' ', '')
_fc = {}
def font(fam, px, wght=700):
    k = (fam, round(px), wght)
    if k not in _fc:
        if fam == 'bric':
            f = ImageFont.truetype(os.path.join(FONTS, 'Bricolage-var.ttf'), max(1, round(px)))
            try: f.set_variation_by_axes([wght])
            except Exception: pass
        else:
            f = ImageFont.truetype(os.path.join(FONTS, f'InstrumentSans-{500 if wght >= 500 else 400}.ttf'), max(1, round(px)))
        _fc[k] = f
    return _fc[k]

class C:
    """Canvas in millimetres."""
    def __init__(s, w, h, bg, pxmm=PXMM):
        s.k = pxmm * SS; s.w, s.h = w, h; s.out = (round(w * pxmm), round(h * pxmm))
        s.im = Image.new('RGB', (round(w * s.k), round(h * s.k)), hexrgb(bg)); s.d = ImageDraw.Draw(s.im)
    def u(s, v): return v * s.k
    def rect(s, x, y, w, h, fill=None, outline=None, lw=0.2):
        s.d.rectangle([s.u(x), s.u(y), s.u(x + w), s.u(y + h)], fill=hexrgb(fill) if fill else None,
                      outline=hexrgb(outline) if outline else None, width=max(1, round(lw * s.k)) if outline else 0)
    def line(s, x0, y0, x1, y1, col, lw=0.2):
        s.d.line([s.u(x0), s.u(y0), s.u(x1), s.u(y1)], fill=hexrgb(col), width=max(1, round(lw * s.k)))
    def circle(s, cx, cy, r, fill=None, outline=None, lw=0.2):
        s.d.ellipse([s.u(cx - r), s.u(cy - r), s.u(cx + r), s.u(cy + r)], fill=hexrgb(fill) if fill else None,
                    outline=hexrgb(outline) if outline else None, width=max(1, round(lw * s.k)) if outline else 0)
    def ring(s, cx, cy, r, sw, level, fill, stroke):
        """Level ring (round 6): `fill` fills the inside of the ring up to `level` from the bottom; ink stroke."""
        k = s.k; ri = r - sw / 2
        m = Image.new('L', s.im.size, 0); md = ImageDraw.Draw(m)
        md.ellipse([(cx - ri) * k, (cy - ri) * k, (cx + ri) * k, (cy + ri) * k], fill=255)
        band = Image.new('L', s.im.size, 0); bd = ImageDraw.Draw(band)
        bd.rectangle([0, (cy + ri - 2 * ri * level) * k, s.im.size[0], (cy + ri) * k], fill=255)
        s.im.paste(Image.new('RGB', s.im.size, hexrgb(fill)), (0, 0), ImageChops.multiply(m, band))
        s.d = ImageDraw.Draw(s.im)
        s.d.ellipse([(cx - r - sw / 2) * k, (cy - r - sw / 2) * k, (cx + r + sw / 2) * k, (cy + r + sw / 2) * k],
                    outline=hexrgb(stroke), width=round(sw * k))
    def text(s, x, y, t, size, col, fam='inst', wght=400, anchor='ls', track=0.0):
        f = font(fam, size * s.k, wght)
        if not track:
            s.d.text((s.u(x), s.u(y)), t, font=f, fill=hexrgb(col), anchor=anchor); return s.tw(t, size, fam, wght)
        tot = sum(f.getlength(c) for c in t) + track * s.k * (len(t) - 1)
        cx = s.u(x) - (tot if anchor[0] == 'r' else tot / 2 if anchor[0] == 'm' else 0)
        for ch in t:
            s.d.text((cx, s.u(y)), ch, font=f, fill=hexrgb(col), anchor='l' + anchor[1]); cx += f.getlength(ch) + track * s.k
        return tot / s.k
    def tw(s, t, size, fam='inst', wght=400): return font(fam, size * s.k, wght).getlength(t) / s.k
    def para(s, x, y, t, size, col, width, lead=1.3, fam='inst', wght=400, bold_prefix=None):
        """Wrapped paragraph; returns y after the last line. bold_prefix: leading words set in 500 weight."""
        words = t.split(' '); lines, cur = [], ''
        for wd in words:
            nxt = (cur + ' ' + wd).strip()
            if s.tw(nxt, size, fam, wght) <= width or not cur: cur = nxt
            else: lines.append(cur); cur = wd
        lines.append(cur)
        for i, ln in enumerate(lines):
            if i == 0 and bold_prefix and ln.startswith(bold_prefix):
                wpx = s.text(x, y, bold_prefix, size, col, fam, 500)
                s.text(x + wpx, y, ln[len(bold_prefix):], size, col, fam, wght)
            else:
                s.text(x, y, ln, size, col, fam, wght)
            y += size * lead
        return y
    def paste_rot(s, other, x, y, angle):
        im = other.im.rotate(angle, expand=True); s.im.paste(im, (round(s.u(x)), round(s.u(y)))); s.d = ImageDraw.Draw(s.im)
    def final(s): return s.im.resize(s.out, Image.LANCZOS)
    def save(s, name):
        s.final().save(os.path.join(OUT, name), optimize=True); print('wrote', name, s.out); return os.path.join(OUT, name)

def logo(c, x, base, size, col=B.INK, level=None):
    """Ring mark + lowercase wordmark. `size` = wordmark font size in mm; baseline at `base`."""
    r = size * 0.30
    c.ring(x + r, base - size * 0.26, r, size * 0.095, (57 - 41.16) / 22 if level is None else level, col, col)
    return c.text(x + 2 * r + size * 0.28, base, B.WORDMARK, size, col, 'bric', 700, track=-size * 0.03) + 2 * r + size * 0.28

def fit_wordmark(target_w):
    tmp = C(10, 10, B.PAPER)
    s = 10.0
    w = 2 * s * 0.30 + s * 0.28 + tmp.text(0, 5, B.WORDMARK, s, B.INK, 'bric', 700, track=-s * 0.03)
    return s * target_w / w

def veg(c, x, y, s):
    c.rect(x, y, s, s, outline=B.VEG, lw=s * 0.1); c.circle(x + s / 2, y + s / 2, s * 0.28, fill=B.VEG)

def fssai_box(c, x, y, w, h):
    """Placeholder roundel for the FSSAI logo (the real logo is applied by the label owner; not reproduced here)."""
    c.rect(x, y, w, h, outline=B.INK, lw=0.15)
    c.text(x + w / 2, y + h * 0.62, 'fssai', h * 0.42, B.INK, 'inst', 500, anchor='ms')

def ean13(c, x, y, w, h, digits12):
    L = ['0001101', '0011001', '0010011', '0111101', '0100011', '0110001', '0101111', '0111011', '0110111', '0001011']
    G = ['0100111', '0110011', '0011011', '0100001', '0011101', '0111001', '0000101', '0010001', '0001001', '0010111']
    R = ['1110010', '1100110', '1101100', '1000010', '1011100', '1001110', '1010000', '1000100', '1001000', '1110100']
    PAR = ['LLLLLL', 'LLGLGG', 'LLGGLG', 'LLGGGL', 'LGLLGG', 'LGGLLG', 'LGGGLL', 'LGLGLG', 'LGLGGL', 'LGGLGL']
    d = [int(ch) for ch in digits12]
    chk = (10 - (sum(d[i] * (3 if i % 2 else 1) for i in range(12)) % 10)) % 10; d.append(chk)
    bits = '101' + ''.join((L if PAR[d[0]][i] == 'L' else G)[d[i + 1]] for i in range(6)) + '01010' + \
           ''.join(R[d[i]] for i in range(7, 13)) + '101'
    m = w / (len(bits) + 9); xx = x + 7 * m
    c.rect(x, y, w, h + 2.2, fill='#FFFFFF')
    for i, b in enumerate(bits):
        guard = i < 3 or 45 <= i < 50 or i >= 92
        if b == '1': c.rect(xx + i * m, y + 0.3, m, h - (0 if guard else 1.0), fill=B.INK)
    s = ''.join(map(str, d)); fs = 1.6
    c.text(x + 3.5 * m, y + h + 1.2, s[0], fs, B.INK, anchor='ms')
    c.text(xx + 24 * m, y + h + 1.2, s[1:7], fs, B.INK, anchor='ms', track=0.35)
    c.text(xx + 71 * m, y + h + 1.2, s[7:], fs, B.INK, anchor='ms', track=0.35)
    return s

# ------------------------------------------------------------------------------------------------ carton faces
def field_mask_poly(c, w, y_perf, tab_d, cx):
    """Polygon for the colour field above the perforation, with the thumb-tab semicircle cut up into it."""
    import math
    pts = [(0, 0), (w, 0), (w, y_perf), (cx + tab_d / 2, y_perf)]
    for i in range(1, 40):
        a = math.pi * i / 40
        pts.append((cx + tab_d / 2 * math.cos(a), y_perf - tab_d / 2 * math.sin(a)))
    pts += [(cx - tab_d / 2, y_perf), (0, y_perf)]
    return pts

def front(fl):
    name, col, lvl, lines = fl
    c = C(W, H, B.PAPER)
    yp, td = Z['perf'] * H, Z['tab_d'] * W
    c.d.polygon([(c.u(a), c.u(b)) for a, b in field_mask_poly(c, W, yp, td, W / 2)], fill=hexrgb(col))
    # perforation: printed nick marks are not printed; the cut is a die line. A faint shadow line is added by the height map.
    c.ring(W / 2, yp * 0.50, W * 0.205, 1.6, lvl, B.PAPER, B.INK)          # ring in the art slot (blind-embossed)
    # label stack on paper, left column with vertical count text (layout-matched)
    x0, x1 = Z['col_x0'] * W, Z['col_x1'] * W
    c.line(x1, Z['perf'] * H + 5.0, x1, Z['net'] * H + 1.2, B.INK, 0.15)
    v = C(Z['net'] * H + 1.2 - (Z['perf'] * H + 5.0), x1 - x0, B.PAPER)
    v.text(v.w / 2, v.h * 0.70, f"{P['COUNT']} sticks x {P['STICK_G']} g", 2.3, B.INK, 'inst', 500, anchor='ms', track=0.25)
    c.paste_rot(v, x0, Z['perf'] * H + 5.0, 90)
    tx = x1 + 3.0
    s = fit_wordmark((W - tx - 4.0) * 0.80)
    logo(c, tx, Z['mark_base'] * H, s)
    c.text(tx, Z['desc_base'] * H, B.FLAVOUR_FOOD_NAME[name], 2.55, B.INK, 'inst', 400)
    ct, cb = Z['chip_top'] * H, Z['chip_bot'] * H
    cw = c.tw(name, 3.6, 'bric', 700) + 4.0
    c.rect(tx, ct, cw, cb - ct, fill=col)
    c.text(tx + 2.0, cb - 1.55, name, 3.6, B.INK, 'bric', 700, track=-0.05)
    c.text(tx, Z['l1'] * H, f"{P['COUNT']} sticks, one flavour, one carton a month.", 2.25, B.STONE)
    c.text(tx, Z['l2'] * H, "Empty one stick into 250 ml of water.", 2.25, B.STONE)
    c.text(tx, Z['net'] * H, B.LABEL['net'], 2.35, B.INK, 'inst', 500)
    veg(c, W - 4.0 - 5.0, Z['perf'] * H + 4.0, 5.0)
    return c

def front_height():
    """Bump map for the front: raised ring (blind emboss) and a dented perforation line with the thumb tab."""
    import math
    k = 8; Wp, Hp = round(W * k), round(H * k); im = Image.new('L', (Wp, Hp), 128); d = ImageDraw.Draw(im)
    yp, td, cx = Z['perf'] * H, Z['tab_d'] * W, W / 2
    r = W * 0.205; cy = yp * 0.5
    d.ellipse([(cx - r - 1.2) * k, (cy - r - 1.2) * k, (cx + r + 1.2) * k, (cy + r + 1.2) * k], outline=210, width=round(2.4 * k))
    # perforation: 3 mm cuts with 1 mm ties (die line), along the front and around the tab
    def dash(p0, p1):
        d.line([p0[0] * k, p0[1] * k, p1[0] * k, p1[1] * k], fill=40, width=max(1, round(0.35 * k)))
    x = 0.0
    while x < W:
        a, b = x, min(x + 3.0, W)
        for (s0, s1) in [(a, b)]:
            if s1 <= cx - td / 2 or s0 >= cx + td / 2: dash((s0, yp), (s1, yp))
        x += 4.0
    n = 12
    for i in range(n):
        a0 = math.pi * i / n; a1 = a0 + math.pi / n * 0.75
        dash((cx + td / 2 * math.cos(a0), yp - td / 2 * math.sin(a0)), (cx + td / 2 * math.cos(a1), yp - td / 2 * math.sin(a1)))
    im = im.filter(ImageFilter.GaussianBlur(k * 0.25)); im.save(os.path.join(OUT, 'a_front_height.png')); print('wrote a_front_height.png')

def side(fl, left=True):
    """Side panels (D x H). The colour field and perforation continue round the sides on a diagonal
    (inferred: the Humantra side was not observable). Left: flavour + ring. Right: legal block."""
    name, col, lvl, lines = fl
    c = C(D, H, B.PAPER); yp = Z['perf'] * H
    # diagonal tear line: front edge at perforation height, back edge at 12 mm (lid hinge stays intact)
    fx, bx = (D, 0) if left else (0, D)   # which x is the front edge (left side seen from outside: front edge on the right)
    c.d.polygon([(c.u(fx), 0), (c.u(fx), c.u(yp)), (c.u(bx), c.u(12)), (c.u(bx), 0)], fill=hexrgb(col))
    if left:
        c.ring(D * 0.62, 16, 8.0, 1.0, lvl, B.PAPER, B.INK)
        y = 74
        for ln in lines:
            c.text(6, y, ln, 9.5, B.INK, 'bric', 700, track=-0.25); y += 9.0
        c.text(6, y + 1.5, B.FLAVOUR_FOOD_NAME[name], 2.3, B.INK)
        c.text(6, y + 5.5, f"{P['COUNT']} sticks x {P['STICK_G']} g", 2.3, B.STONE)
        logo(c, 6, H - 7, 4.2)
    else:
        L = B.LABEL; brand = B.WORDMARK.capitalize()
        y = 64; x = 5; wdt = D - 10
        fssai_box(c, x, y - 3, 11, 6)
        c.text(x + 13, y, L['lic_owner'], 2.0, B.INK, 'inst', 500)
        c.text(x + 13, y + 2.9, 'Manufacturer ' + L['lic_mfr'], 1.8, B.INK)
        y += 8.5
        for t in (L['marketed'].format(BRAND=brand), L['manufactured'], L['care'], L['origin']):
            y = c.para(x, y, t, 1.85, B.INK, wdt, 1.28) + 0.6
        ean13(c, x, y + 1.0, 30, 11, L['ean'])
        veg(c, D - 5 - 5, y + 2.0, 5)
    return c

def back(fl):
    name, col, lvl, lines = fl
    L = B.LABEL; c = C(W, H, B.PAPER)
    c.rect(0, 0, W, 10, fill=col)
    logo(c, 6, 7.0, 4.2)
    c.text(W - 6, 7.0, name, 3.6, B.INK, 'bric', 700, anchor='rs')
    x, wdt = 6, W - 12
    y = 15.0
    c.text(x, y, B.FLAVOUR_FOOD_NAME[name], 2.8, B.INK, 'inst', 500); y += 3.8
    y = c.para(x, y, 'Ingredients: ' + B.INGREDIENTS[name], 2.05, B.INK, wdt, 1.3, bold_prefix='Ingredients:') + 0.4
    y = c.para(x, y, L['allergen'], 2.05, B.INK, wdt, 1.3) + 1.2
    # nutrition table
    tw0, tw1, tw2 = x, x + wdt * 0.60, x + wdt
    c.rect(x, y - 0.2, wdt, 0.25, fill=B.INK)
    y += 3.0; c.text(x, y, 'Nutrition information', 2.4, B.INK, 'inst', 500)
    y += 2.8; c.text(x, y, f"Serving size 5 g (1 stick). Servings per pack {P['COUNT']}.", 1.9, B.INK)
    y += 1.4; c.line(x, y, x + wdt, y, B.INK, 0.12); y += 2.6
    c.text(tw0, y, 'Approx. values', 1.9, B.INK, 'inst', 500); c.text(tw1, y, 'Per 100 g', 1.9, B.INK, 'inst', 500, anchor='rs')
    c.text(tw2, y, 'Per serving (5 g)', 1.9, B.INK, 'inst', 500, anchor='rs')
    y += 1.2; c.line(x, y, x + wdt, y, B.INK, 0.25)
    for lab, a, b in B.NUTRITION:
        y += 2.45; ind = lab.startswith('  ')
        c.text(tw0 + (2.0 if ind else 0), y, lab.strip(), 1.95, B.INK); c.text(tw1, y, a, 1.95, B.INK, anchor='rs')
        c.text(tw2, y, b, 1.95, B.INK, anchor='rs'); y += 0.8; c.line(x, y, x + wdt, y, '#B9B4A8', 0.08)
    c.rect(x, y + 0.2, wdt, 0.25, fill=B.INK); y += 3.6
    y = c.para(x, y, 'How to use: ' + L['use'], 2.05, B.INK, wdt, 1.3, bold_prefix='How to use:') + 0.3
    y = c.para(x, y, 'Storage: ' + L['storage'], 2.05, B.INK, wdt, 1.3, bold_prefix='Storage:') + 0.8
    # legal metrology block
    c.rect(x, y - 0.2, wdt, 0.25, fill=B.INK); y += 3.2
    c.text(x, y, L['net'], 2.5, B.INK, 'inst', 500); y += 3.4
    c.text(x, y, L['mrp'], 2.5, B.INK, 'inst', 500); y += 2.6
    print('back batch box top y mm', round(y, 1))
    # batch/date box (inkjet at fill time in reality; dummy code shown)
    c.rect(x, y - 0.6, wdt * 0.62, 7.6, outline=B.INK, lw=0.12)
    c.text(x + 1.5, y + 2.2, f"{L['batch']}   {L['mfg']}", 1.95, B.INK)
    c.text(x + 1.5, y + 5.4, L['bb'], 1.95, B.INK)
    fssai_box(c, x + wdt - 13, y - 0.6, 13, 7.6)
    return c

def top(fl):
    name, col, lvl, lines = fl
    c = C(W, D, B.PAPER)
    s = fit_wordmark(W * 0.55); logo(c, (W - W * 0.55) / 2, D * 0.55, s)
    c.text(W / 2, D * 0.55 + 7.5, name, 3.4, B.INK, 'bric', 700, anchor='ms')
    return c

def bottom(fl):
    c = C(W, D, B.PAPER); c.text(W / 2, D / 2, B.LABEL['origin'], 2.2, B.STONE, anchor='ms'); return c

def tuck(fl):
    c = C(W, P['TUCK'], B.PAPER); return c

def lid_inside(fl):
    """Inner face of the lid: 30-dot day tracker arranged as a ring (one dot per stick)."""
    import math
    name, col, lvl, lines = fl
    c = C(W, D, '#EFEAE0')
    cx, cy, R = W / 2, D / 2 + 1.5, 23.5
    n = P['COUNT']
    for i in range(n):
        a = -math.pi / 2 + 2 * math.pi * i / n
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        c.circle(x, y, 2.25, outline=B.INK, lw=0.42)
        if i < 0: pass
        c.text(x, y + 0.7, str(i + 1), 1.95, B.INK, 'inst', 500, anchor='ms')
    c.ring(cx, cy - 2.5, 6.0, 0.9, lvl, col, B.INK)
    c.text(cx, cy + 8.2, f"{n} sticks", 2.6, B.INK, 'bric', 700, anchor='ms')
    c.text(cx, cy + 11.8, 'mark one each day', 2.2, B.INK, anchor='ms')
    c.text(W / 2, 4.6, 'this month', 2.2, B.STONE, 'inst', 500, anchor='ms')
    return c

def card(fl, face):
    name, col, lvl, lines = fl
    cw, ch = P['INSERT']
    if face == 'front':
        c = C(cw, ch, col)
        c.ring(cw / 2, ch * 0.36, cw * 0.30, 2.0, lvl, B.PAPER, B.INK)
        c.text(7, ch - 24, 'day one', 9.0, B.INK, 'bric', 700, track=-0.25)
        c.text(7, ch - 16, f"{name}, {P['COUNT']} sticks", 3.6, B.INK, 'inst', 500)
        logo(c, 7, ch - 7, 4.2)
    else:
        c = C(cw, ch, B.PAPER)
        logo(c, 7, 13, 4.6)
        y = 28; c.text(7, y, 'how it works', 5.2, B.INK, 'bric', 700, track=-0.1); y += 9
        steps = ['Tear a stick open at the notch.', 'Empty it into 250 ml of water.', 'Stir until dissolved. Serve cool.',
                 'Mark the day inside the lid.']
        for i, t in enumerate(steps):
            c.circle(10, y - 1.2, 3.0, fill=col); c.text(10, y, str(i + 1), 3.2, B.INK, 'bric', 700, anchor='ms')
            c.para(16, y, t, 3.0, B.INK, cw - 23, 1.3); y += 10
        c.line(7, ch - 22, cw - 7, ch - 22, B.INK, 0.15)
        c.text(7, ch - 15, 'Questions about your carton:', 2.6, B.STONE)
        c.text(7, ch - 11, 'hello@example.invalid', 2.6, B.INK, 'inst', 500)
    return c

# ------------------------------------------------------------------------------------------------ sticks (32 x 108)
SW, SL, SEAL = B.STICK_W, B.STICK_L, B.STICK_SEAL
def stick_front(fl):
    """Round-6 stick layout kept (brand horizontal at top, flavour at foot: the round-6 distance fix);
    zone split colour above / paper below mirrors the carton."""
    name, col, lvl, lines = fl
    c = C(SW, SL, B.PAPER, pxmm=30)
    split = SEAL + (SL - 2 * SEAL) * 0.56
    c.rect(0, 0, SW, split, fill=col)
    for yy in (2.2, 3.6, 5.0): c.rect(2, yy, SW - 4, 0.35, fill=B.INK)   # crimp-zone print bars (round 6)
    logo(c, 4.0, SEAL + 6.0, 4.6)
    c.ring(SW / 2, SEAL + 25.0, 8.6, 1.1, lvl, B.PAPER, B.INK)
    y = split + 9.5
    for ln in lines:
        c.text(4.0, y, ln, 6.2, B.INK, 'bric', 700, track=-0.15); y += 5.8
    c.text(4.0, y - 1.6, 'Instant drink mix', 1.9, B.INK)
    yb = SL - SEAL - 3.2
    c.text(4.0, yb, f"Net qty {P['STICK_G']} g", 1.9, B.INK, 'inst', 500)
    veg(c, SW - 4.0 - 3.2, yb - 2.6, 3.2)
    # bottom seal: colour band
    c.rect(0, SL - SEAL, SW, SEAL, fill=col)
    return c

def stick_back(fl):
    name, col, lvl, lines = fl
    L = B.LABEL; c = C(SW, SL, B.PAPER, pxmm=30)
    c.rect(0, 0, SW, SEAL, fill=col); c.rect(0, SL - SEAL, SW, SEAL, fill=col)
    x, wdt = 3.2, SW - 6.4; y = SEAL + 4.5
    c.text(x, y, B.FLAVOUR_FOOD_NAME[name].split(', ')[1], 2.0, B.INK, 'inst', 500); y += 3.0
    y = c.para(x, y, 'Ingredients: ' + B.INGREDIENTS[name], 1.45, B.INK, wdt, 1.28, bold_prefix='Ingredients:') + 0.8
    y = c.para(x, y, L['stick_use'] + '. ' + L['stick_store'] + '.', 1.45, B.INK, wdt, 1.28) + 0.8
    y = c.para(x, y, L['stick_mrp'], 1.45, B.INK, wdt, 1.28) + 0.8
    y = c.para(x, y, L['marketed'].format(BRAND=B.WORDMARK.capitalize()).split(',')[0] + '.', 1.45, B.INK, wdt, 1.28)
    y = c.para(x, y, 'hello@example.invalid', 1.45, B.INK, wdt, 1.28) + 1.0
    fssai_box(c, x, y, 7.5, 4.0); c.text(x + 9, y + 2.9, L['lic_owner'], 1.4, B.INK)
    # coding box (thermal print at fill time; dummy code)
    yb = SL - SEAL - 9.0
    c.rect(x, yb, 25, 6, outline=B.INK, lw=0.1)
    c.text(x + 1.0, yb + 2.5, 'B2612-001  MFG 12/2026', 1.45, B.INK, 'inst', 500)
    c.text(x + 1.0, yb + 4.9, 'BB 12/2027', 1.45, B.INK, 'inst', 500)
    return c

def stick_height():
    """Crimp serrations at both seals + centre fin seal on the back half. Left half front, right half back."""
    k = 10; Wp, Hp = round(SW * k), round(SL * k)
    im = Image.new('L', (2 * Wp, Hp), 128); d = ImageDraw.Draw(im); sl = round(SEAL * k)
    for side in (0, 1):
        for x in range(side * Wp, side * Wp + Wp, 9):
            d.rectangle([x, 0, x + 4, sl], fill=190); d.rectangle([x, Hp - sl, x + 4, Hp], fill=190)
    d.rectangle([Wp + Wp // 2 - 15, sl, Wp + Wp // 2 + 15, Hp - sl], fill=170)
    im.filter(ImageFilter.GaussianBlur(1.2)).save(os.path.join(OUT, 'a_stick_height.png')); print('wrote a_stick_height.png')

# ------------------------------------------------------------------------------------------------ dieline sheet
def dieline(fl, faces):
    """Reverse-tuck-end layout: glue | side R | front | side L | back across; lid + tuck on the back panel top,
    bottom tuck on the front panel. Cut = solid ink, fold = dashed. Art from the face PNGs."""
    name = fl[0]; S = 6  # px per mm
    G, T = P['GLUE'], P['TUCK']
    cols = [('glue', G), ('sideL', D), ('front', W), ('sideR', D), ('back', W)]   # outside view, left to right
    X = {}; xx = 20
    for k, wdt in cols: X[k] = xx; xx += wdt
    top_y = 20 + T + D; tot_w = xx + 20; tot_h = top_y + H + D + T + 50
    im = Image.new('RGB', (round(tot_w * S), round(tot_h * S)), (255, 255, 255)); d = ImageDraw.Draw(im)
    def put(face, x, y, w, h, rot=0):
        f = faces[face].final().rotate(rot, expand=True).resize((round(w * S), round(h * S)), Image.LANCZOS)
        im.paste(f, (round(x * S), round(y * S)))
    put('sideR', X['sideR'], top_y, D, H); put('front', X['front'], top_y, W, H)
    put('sideL', X['sideL'], top_y, D, H); put('back', X['back'], top_y, W, H)
    put('top', X['back'], top_y - D, W, D, 180)                     # lid hinged on back panel (reads upside down flat)
    put('tuck', X['back'], top_y - D - T, W, T)
    put('bottom', X['front'], top_y + H, W, D)                     # bottom tuck hinged on front panel
    d.rectangle([X['glue'] * S, (top_y + 4) * S, (X['glue'] + G) * S, (top_y + H - 4) * S], fill=(236, 232, 224))
    ink = hexrgb(B.INK); red = (200, 40, 40)
    def cut(pts): d.line([(a * S, b * S) for a, b in pts], fill=ink, width=3)
    def fold(p0, p1):
        import math
        n = int(math.dist(p0, p1) / 2.0)
        for i in range(0, n, 2):
            a = [p0[j] + (p1[j] - p0[j]) * i / n for j in (0, 1)]; b = [p0[j] + (p1[j] - p0[j]) * (i + 1) / n for j in (0, 1)]
            d.line([a[0] * S, a[1] * S, b[0] * S, b[1] * S], fill=red, width=2)
    yb = top_y + H
    # body outline
    cut([(X['glue'], top_y + 4), (X['glue'], yb - 4), (X['sideL'], yb)])
    cut([(X['glue'], top_y + 4), (X['sideL'], top_y)])
    for k in ('sideL', 'front', 'sideR', 'back'): fold((X[k], top_y), (X[k], yb))
    fold((X['back'] + W, top_y), (X['back'] + W, top_y))
    cut([(X['back'] + W, top_y), (X['back'] + W, yb)])
    # dust flaps (top on sides, bottom on sides)
    for k in ('sideR', 'sideL'):
        cut([(X[k], top_y), (X[k] + 3, top_y - D * 0.45), (X[k] + D - 3, top_y - D * 0.45), (X[k] + D, top_y)])
        cut([(X[k], yb), (X[k] + 3, yb + D * 0.45), (X[k] + D - 3, yb + D * 0.45), (X[k] + D, yb)])
        fold((X[k], top_y), (X[k] + D, top_y)); fold((X[k], yb), (X[k] + D, yb))
    # lid + tuck on back
    xb = X['back']
    cut([(xb, top_y), (xb, top_y - D), (xb + 2, top_y - D - T + 2), (xb + W - 2, top_y - D - T + 2), (xb + W, top_y - D), (xb + W, top_y)])
    fold((xb, top_y), (xb + W, top_y)); fold((xb, top_y - D), (xb + W, top_y - D))
    put('tuck', xb, top_y - D - T, W, T)
    # bottom panel + tuck on front
    xf = X['front']
    cut([(xf, yb), (xf, yb + D), (xf + 2, yb + D + T - 2), (xf + W - 2, yb + D + T - 2), (xf + W, yb + D), (xf + W, yb)])
    fold((xf, yb), (xf + W, yb)); fold((xf, yb + D), (xf + W, yb + D))
    # perforation (tear line) on front + sides, drawn as a cut with ties
    import math
    yp = top_y + Z['perf'] * H; td = Z['tab_d'] * W; cx = xf + W / 2
    for x0 in range(0, int(W), 4):
        a, b = xf + x0, xf + min(x0 + 3, W)
        if b <= cx - td / 2 or a >= cx + td / 2: d.line([a * S, yp * S, b * S, yp * S], fill=ink, width=2)
    for i in range(12):
        a0 = math.pi * i / 12; a1 = a0 + math.pi / 16
        d.line([(cx + td / 2 * math.cos(a0)) * S, (yp - td / 2 * math.sin(a0)) * S,
                (cx + td / 2 * math.cos(a1)) * S, (yp - td / 2 * math.sin(a1)) * S], fill=ink, width=2)
    # labels
    f = ImageFont.truetype(os.path.join(FONTS, 'InstrumentSans-500.ttf'), 34); fs = ImageFont.truetype(os.path.join(FONTS, 'InstrumentSans-400.ttf'), 26)
    d.text((20 * S, 6 * S), f"Pack A dieline sketch, {name}: reverse tuck end, {W:.0f} x {H:.0f} x {D:.0f} mm, "
           f"{P['COUNT']} sticks. INTERNAL CONCEPT, not a printer dieline.", font=f, fill=ink)
    yl = (tot_h - 26) * S
    for i, t in enumerate(["Solid ink = cut. Red dashes = fold. Short ink dashes on the front = tear perforation with thumb tab;",
                           "it continues diagonally across both sides (the coloured triangles). Glue flap shaded. Lid inside: 30-dot tracker (reverse print).",
                           "Bleed, grain, clearances and the side perforation come from the printer's structural designer. Dummy label values."]):
        d.text((20 * S, yl - 40 + i * 32), t, font=fs, fill=ink)
    im.save(os.path.join(OUT, f'a_dieline_{tag(name)}.png'), optimize=True); print('wrote dieline', im.size)

def flats_sheet(fl, faces):
    """All flats for one flavour on one sheet at a common scale, captioned."""
    name = fl[0]; S = 6
    order = [('front', 'Front'), ('back', 'Back'), ('sideL', 'Side, left'), ('sideR', 'Side, right'),
             ('top', 'Top'), ('lid_in', 'Lid inside (tracker)'), ('card_front', 'Insert card, front'), ('card_back', 'Insert card, back'),
             ('stick_front', 'Stick, front'), ('stick_back', 'Stick, back')]
    tiles = []
    for k, lab in order:
        im = faces[k].final(); pxmm = faces[k].out[0] / faces[k].w
        tiles.append((im.resize((round(im.width / pxmm * S), round(im.height / pxmm * S)), Image.LANCZOS), lab))
    gap = 60; rows = [tiles[:4], tiles[4:]]
    wmax = max(sum(t.width for t, _ in r) + gap * (len(r) + 1) for r in rows)
    hs = [max(t.height for t, _ in r) + 60 for r in rows]
    sheet = Image.new('RGB', (wmax, sum(hs) + 120), (226, 223, 216)); d = ImageDraw.Draw(sheet)
    f = ImageFont.truetype(os.path.join(FONTS, 'InstrumentSans-500.ttf'), 30)
    d.text((gap, 30), f"Pack A flats, {name}, all at the same scale (6 px per mm). INTERNAL CONCEPT. Dummy label values.", font=f, fill=hexrgb(B.INK))
    y = 100
    for r, hh in zip(rows, hs):
        x = gap
        for t, lab in r:
            sheet.paste(t, (x, y)); d.text((x, y + t.height + 12), lab, font=f, fill=hexrgb(B.INK)); x += t.width + gap
        y += hh
    sheet.save(os.path.join(OUT, f'a_flats_{tag(name)}.png'), optimize=True); print('wrote flats sheet', sheet.size)

if __name__ == '__main__':
    only = sys.argv[3] if len(sys.argv) > 3 else None
    front_height(); stick_height()
    for fl in B.FLAVOURS:
        if only and tag(fl[0]) != only: continue
        t = tag(fl[0])
        faces = dict(front=front(fl), back=back(fl), sideL=side(fl, True), sideR=side(fl, False), top=top(fl),
                     bottom=bottom(fl), tuck=tuck(fl), lid_in=lid_inside(fl), card_front=card(fl, 'front'),
                     card_back=card(fl, 'back'), stick_front=stick_front(fl), stick_back=stick_back(fl))
        for k, cv in faces.items(): cv.save(f'a_{t}_{k}.png')
        dieline(fl, faces); flats_sheet(fl, faces)
