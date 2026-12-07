"""Builds the pack print textures from the round-6 art (light paper carton, level ring + wordmark).
Usage: python make_textures.py <fonts_dir> <out_dir>
fonts_dir holds the OFL fonts extracted from brand/round-6/round-6.html:
  Bricolage-var.ttf (variable, wght), InstrumentSans-400.ttf, InstrumentSans-500.ttf
Geometry follows the round-6 SVG viewBoxes: carton front 300x420 units, stick 90x300 units.
Deliberate departures from round 6 (logged in pack-assumptions.md):
  - the two grey placeholder lines ("net quantity [__ g]...", "FSSAI logo... [back panel]") are left out:
    the label block stays empty until the Brand Strategist and Product Developer supply real content;
  - "3 flavours · 20 sticks" is set as "3 flavours, 20 sticks" (no middle dot).
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brand_config as B

FONTS, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
SS = 3  # supersample factor

def hexrgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

class Canvas:
    def __init__(self, w_units, h_units, px_per_unit, bg):
        self.k = px_per_unit * SS
        self.size = (round(w_units * px_per_unit), round(h_units * px_per_unit))
        self.im = Image.new('RGB', (round(w_units * self.k), round(h_units * self.k)), hexrgb(bg))
        self.d = ImageDraw.Draw(self.im)
    def u(self, v): return v * self.k
    def rect(self, x, y, w, h, fill, opacity=1.0):
        if opacity < 1:
            ov = Image.new('RGBA', self.im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            od.rectangle([self.u(x), self.u(y), self.u(x + w), self.u(y + h)], fill=hexrgb(fill) + (int(255 * opacity),))
            self.im.paste(Image.alpha_composite(self.im.convert('RGBA'), ov).convert('RGB')); self.d = ImageDraw.Draw(self.im)
        else:
            self.d.rectangle([self.u(x), self.u(y), self.u(x + w) - 1, self.u(y + h) - 1], fill=hexrgb(fill))
    def poly(self, pts, fill):
        self.d.polygon([(self.u(a), self.u(b)) for a, b in pts], fill=hexrgb(fill))
    def ring(self, cx, cy, r_clip, r_stroke, stroke_w, level, fill_col, stroke_col):
        """Round-6 level ring: a disc of fill_col filling `level` of the ring from the bottom, then a stroked ring."""
        k = self.k
        mask = Image.new('L', self.im.size, 0); md = ImageDraw.Draw(mask)
        md.ellipse([(cx - r_clip) * k, (cy - r_clip) * k, (cx + r_clip) * k, (cy + r_clip) * k], fill=255)
        top = cy + r_clip - 2 * r_clip * level
        band = Image.new('L', self.im.size, 0); bd = ImageDraw.Draw(band)
        bd.rectangle([0, top * k, self.im.size[0], (cy + r_clip) * k], fill=255)
        from PIL import ImageChops
        m = ImageChops.multiply(mask, band)
        self.im.paste(Image.new('RGB', self.im.size, hexrgb(fill_col)), (0, 0), m); self.d = ImageDraw.Draw(self.im)
        ro, ri = r_stroke + stroke_w / 2, r_stroke - stroke_w / 2
        self.d.ellipse([(cx - ro) * k, (cy - ro) * k, (cx + ro) * k, (cy + ro) * k], outline=hexrgb(stroke_col), width=round(stroke_w * k))
    def text(self, x, y_base, s, size, fill, weight=700, family='bric', anchor='ls', tracking=0.0):
        f = font(family, size * self.k, weight)
        if tracking == 0:
            self.d.text((self.u(x), self.u(y_base)), s, font=f, fill=hexrgb(fill), anchor=anchor); return
        # manual tracking (letter-spacing in units)
        total = sum(f.getlength(c) for c in s) + tracking * self.k * (len(s) - 1)
        cx = self.u(x) - (total if anchor[0] == 'r' else total / 2 if anchor[0] == 'm' else 0)
        for c in s:
            self.d.text((cx, self.u(y_base)), c, font=f, fill=hexrgb(fill), anchor='l' + anchor[1]); cx += f.getlength(c) + tracking * self.k
    def save(self, name):
        self.im.resize(self.size, Image.LANCZOS).save(os.path.join(OUT, name), optimize=True)
        print('wrote', name, self.size)

_fc = {}
def font(family, px, weight):
    key = (family, round(px), weight)
    if key not in _fc:
        if family == 'bric':
            f = ImageFont.truetype(os.path.join(FONTS, 'Bricolage-var.ttf'), round(px))
            try: f.set_variation_by_axes([weight])
            except Exception as e: print('variation failed', e)
        else:
            f = ImageFont.truetype(os.path.join(FONTS, f'InstrumentSans-{500 if weight >= 500 else 400}.ttf'), round(px))
        _fc[key] = f
    return _fc[key]

def logo(c, x, y, scale=1.0, col=B.INK):
    """Ring mark + wordmark, round-6 proportions (ring r=11 clip, 9.5 stroke r, 3 stroke; wordmark 32 at baseline +12)."""
    s = scale
    c.ring(x, y, 11 * s, 9.5 * s, 3 * s, (57 - 41.16) / 22, col, col)
    c.text(x + 20 * s, y + 12 * s, B.WORDMARK, 32 * s, col, 700, tracking=-1 * s)

PX = 6  # px per svg unit for cartons -> 1800x2520 front
# ---------- variety carton front ----------
def carton_front_variety():
    c = Canvas(300, 420, PX, B.PAPER)
    logo(c, 36, 46)
    c.text(282, 80, B.DESCRIPTOR, 10, B.STONE, family='inst', weight=400, anchor='rs')
    # clipped colour field with chamfered top-left (round 6 path M56 90 H282 V338 H18 V128 Z)
    field = Image.new('L', c.im.size, 0); fd = ImageDraw.Draw(field)
    fd.polygon([(c.u(56), c.u(90)), (c.u(282), c.u(90)), (c.u(282), c.u(338)), (c.u(18), c.u(338)), (c.u(18), c.u(128))], fill=255)
    sub = Canvas(300, 420, PX, B.PAPER)
    for i, (name, col, lvl, lines) in enumerate(B.FLAVOURS):
        x0 = 18 + 88 * i
        sub.rect(x0, 90, 88, 250, col)
        sub.ring(x0 + 44, 172, 24, 22.25, 3.5, lvl, B.PAPER, B.INK)
        for j, ln in enumerate(lines):
            sub.text(x0 + 10, 318 - 22 * (len(lines) - 1 - j), ln, 22, B.INK, 700, tracking=-.5)
    c.im.paste(sub.im, (0, 0), field); c.d = ImageDraw.Draw(c.im)
    c.text(22, 366, f"{len(B.FLAVOURS)} flavours, 20 sticks", 14, B.INK, family='inst', weight=500)
    veg(c, 256, 356)
    c.save('carton_variety_front.png')

def veg(c, x, y):
    k = c.k
    c.d.rectangle([c.u(x), c.u(y), c.u(x + 20), c.u(y + 20)], outline=hexrgb(B.VEG), width=round(2 * k))
    c.d.ellipse([c.u(x + 10 - 5.6), c.u(y + 10 - 5.6), c.u(x + 10 + 5.6), c.u(y + 10 + 5.6)], fill=hexrgb(B.VEG))

def carton_front_single(idx):
    name, col, lvl, lines = B.FLAVOURS[idx]
    c = Canvas(300, 420, PX, B.PAPER)
    logo(c, 36, 46)
    c.text(282, 80, B.DESCRIPTOR, 10, B.STONE, family='inst', weight=400, anchor='rs')
    field = Image.new('L', c.im.size, 0); fd = ImageDraw.Draw(field)
    fd.polygon([(c.u(56), c.u(90)), (c.u(282), c.u(90)), (c.u(282), c.u(338)), (c.u(18), c.u(338)), (c.u(18), c.u(128))], fill=255)
    sub = Canvas(300, 420, PX, B.PAPER)
    sub.rect(18, 90, 264, 250, col)
    sub.ring(212, 178, 58, 55.5, 5, lvl, B.PAPER, B.INK)
    size = 56 if len(lines) == 1 else 50
    for j, ln in enumerate(lines):
        sub.text(30, 318 - size * 0.95 * (len(lines) - 1 - j), ln, size, B.INK, 700, tracking=-.5)
    c.im.paste(sub.im, (0, 0), field); c.d = ImageDraw.Draw(c.im)
    c.text(22, 366, "20 sticks", 14, B.INK, family='inst', weight=500)
    veg(c, 256, 356)
    c.save(f'carton_{name.replace(" ", "")}_front.png')

def carton_side(tag, cols):
    # side panel D x H in mm -> units scaled to the front's 300 units per CARTON_W mm
    upm = 300 / B.CARTON_W
    w, h = B.CARTON_D * upm, B.CARTON_H * upm
    c = Canvas(w, h, PX, B.PAPER)
    # vertical wordmark reading bottom-to-top: draw on a horizontal sub-image, rotate 90 degrees
    sub = Canvas(h, w, PX, B.PAPER)
    logo(sub, 120, w / 2 - 6, scale=1.15)
    c.im.paste(sub.im.rotate(90, expand=True), (0, 0)); c.d = ImageDraw.Draw(c.im)
    # colour band at the foot, split per flavour
    bw = (w - 36) / len(cols)
    for i, col in enumerate(cols):
        c.rect(18 + bw * i, h - 82, bw, 50, col)
    c.save(f'carton_{tag}_side.png')

def carton_top(tag):
    upm = 300 / B.CARTON_W
    w, h = 300, B.CARTON_D * upm  # front edge is the bottom of the image
    c = Canvas(w, h, PX, B.PAPER)
    logo(c, w / 2 - 70, h / 2 - 6, scale=1.0)
    c.rect(0, h - 0.9, w, 0.9, '#C9C2B2')  # faint tuck-flap fold line along the front edge
    c.save(f'carton_{tag}_top.png')

def carton_back(tag):
    c = Canvas(300, 420, PX, B.PAPER)
    logo(c, 36, 46, scale=0.8)
    c.save(f'carton_{tag}_back.png')

# ---------- sticks ----------
SPX = 12  # px per unit -> 1080 x 3600
def stick_front(idx):
    name, col, lvl, lines = B.FLAVOURS[idx]
    c = Canvas(90, 300, SPX, col)
    for y in (8, 13, 18):
        c.rect(6, y, 78, 1.5, B.INK, opacity=.55)
    c.ring(15, 40, 7, 6.0, 2, (47 - 36.92) / 14, B.INK, B.INK)
    c.text(26, 45, B.WORDMARK, 14, B.INK, 700, tracking=-.4)
    c.ring(45, 140, 27, 25.25, 3.5, lvl, B.PAPER, B.INK)
    for j, ln in enumerate(lines):
        c.text(9, 284 - 22 * (len(lines) - 1 - j), ln, 22, B.INK, 700, tracking=-.5)
    c.save(f'stick_{name.replace(" ", "")}_front.png')

def stick_back(idx):
    name, col, lvl, lines = B.FLAVOURS[idx]
    c = Canvas(90, 300, SPX, col)
    # longitudinal fin seal in the centre (slightly darker, printed over by the laminate)
    c.rect(40, 0, 10, 300, '#000000', opacity=.06)
    c.ring(20, 60, 7, 6.0, 2, (47 - 36.92) / 14, B.INK, B.INK)
    c.save(f'stick_{name.replace(" ", "")}_back.png')

def stick_height():
    """Greyscale height map shared by all sticks: crimp serrations in both end seals, fin seal ridge on the back half.
    Layout: left half = front face, right half = back face (each 90x300 units)."""
    W, H = 180 * 6, 300 * 6
    im = Image.new('L', (W, H), 128); d = ImageDraw.Draw(im)
    seal = B.STICK_SEAL / B.STICK_L * H
    for side in (0, 1):
        x0 = side * W // 2
        for x in range(x0, x0 + W // 2, 9):
            d.rectangle([x, 0, x + 4, seal], fill=190); d.rectangle([x, H - seal, x + 4, H], fill=190)
    # fin seal on the back face
    d.rectangle([W // 2 + 40 * 6, seal, W // 2 + 50 * 6, H - seal], fill=170)
    im = im.filter(ImageFilter.GaussianBlur(1.2))
    im.save(os.path.join(OUT, 'stick_height.png')); print('wrote stick_height.png')

carton_front_variety()
for i in range(len(B.FLAVOURS)):
    carton_front_single(i); stick_front(i); stick_back(i)
    nm = B.FLAVOURS[i][0].replace(" ", "")
    carton_side(nm, [B.FLAVOURS[i][1]]); carton_top(nm); carton_back(nm)
carton_side('variety', [f[1] for f in B.FLAVOURS]); carton_top('variety'); carton_back('variety')
stick_height()
