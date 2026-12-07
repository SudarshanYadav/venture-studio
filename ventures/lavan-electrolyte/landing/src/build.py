#!/usr/bin/env python3
"""Builds ../index.html: one self-contained file. Fonts (OFL) are copied from brand/round-6/round-6.html."""
import re, pathlib
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
r6 = (ROOT.parent / 'brand/round-6/round-6.html').read_text()
FONTS = ''.join(re.findall(r'@font-face\{[^}]*\}', r6))
assert FONTS.count('@font-face') == 3

INK, PAPER, MUT = '#14201B', '#F6F1E7', '#5A5E55'
YEL, ORA, GRN = '#F2D22E', '#EE6A1F', '#7BAE3F'
_n = [0]
def uid():
    _n[0] += 1
    return 'k%d' % _n[0]

def ring(cx, cy, r, sw, frac, fill, stroke):
    c = uid()
    y = cy + r - 2 * r * frac
    return ('<clipPath id="%s"><circle cx="%s" cy="%s" r="%s"/></clipPath><g clip-path="url(#%s)">'
            '<rect x="%s" y="%.2f" width="%s" height="%.2f" fill="%s"/></g>'
            '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>') % (
        c, cx, cy, r, c, cx - r, y, 2 * r, 2 * r * frac + 4, fill, cx, cy, r - sw / 2, stroke, sw)

def T(x, y, size, txt, fill, w=700, ls=-.5, fam='Bricolage Grotesque', anchor=''):
    return '<text x="%s" y="%s"%s font-family="%s" font-weight="%s" font-size="%s" letter-spacing="%s" fill="%s">%s</text>' % (
        x, y, (' text-anchor="%s"' % anchor) if anchor else '', fam, w, size, ls, fill, txt)

FL = [('nimbu', YEL, 1/3, ['nimbu']), ('orange', ORA, 2/3, ['orange']), ('aam panna', GRN, 1.0, ['aam', 'panna'])]

def wordmark(ringon, h=46, col='currentColor'):
    if ringon:
        return ('<svg viewBox="0 0 330 70" height="%d" role="img" aria-label="maximus">%s%s</svg>' %
                (h, ring(26, 35, 17, 4, .62, col, col), T(54, 52, 52, 'maximus', col, ls=-1.5)))
    return '<svg viewBox="0 0 270 70" height="%d" role="img" aria-label="maximus">%s</svg>' % (h, T(4, 52, 52, 'maximus', col, ls=-1.5))

def stick(i, ringon, width=70, rot=0, cls=''):
    name, col, fr, lines = FL[i]
    s = '<svg viewBox="0 0 90 300" width="%s" class="stick %s" role="img" aria-label="%s stick, illustrative concept" style="transform:rotate(%sdeg)">' % (width, cls, name, rot)
    s += '<rect x="1" y="1" width="88" height="298" rx="3" fill="%s" stroke="#00000033"/>' % col
    for y in (8, 13, 18):
        s += '<rect x="6" y="%d" width="78" height="1.5" fill="%s" opacity=".55"/>' % (y, INK)
    if ringon:
        s += ring(15, 40, 7, 2, .62, INK, INK) + T(26, 45, 14, 'maximus', INK, ls=-.4)
    else:
        s += T(9, 45, 14, 'maximus', INK, ls=-.4)
    s += ring(45, 140, 27, 3.5, fr, PAPER, INK)
    if len(lines) == 1:
        s += T(9, 284, 22, lines[0], INK)
    else:
        s += T(9, 262, 22, lines[0], INK) + T(9, 284, 22, lines[1], INK)
    return s + '</svg>'

def carton(dark, ringon, which=None, width=260):
    """which=None: variety carton; 0/1/2: single flavour."""
    bg = INK if dark else PAPER
    fg = PAPER if dark else INK
    sub = PAPER if dark else MUT
    s = '<svg viewBox="0 0 300 420" width="%s" class="carton" role="img" aria-label="%s carton, illustrative concept"><rect x="1" y="1" width="298" height="418" rx="8" fill="%s" stroke="#00000033"/>' % (
        width, 'variety' if which is None else FL[which][0], bg)
    if ringon:
        s += ring(36, 46, 11, 3, .62, fg, fg) + T(56, 58, 32, 'maximus', fg, ls=-1)
    else:
        s += T(22, 58, 32, 'maximus', fg, ls=-1)
    s += T(282, 80, 10, 'electrolyte mix', sub, w=400, ls=0, fam='Instrument Sans', anchor='end')
    cp = uid()
    s += '<clipPath id="%s"><path d="M56 90 H282 V338 H18 V128 Z"/></clipPath><g clip-path="url(#%s)">' % (cp, cp)
    if which is None:
        xs = [18, 106, 194]
        for i, (name, col, fr, lines) in enumerate(FL):
            x = xs[i]
            s += '<rect x="%d" y="90" width="88" height="250" fill="%s"/>' % (x, col)
            s += ring(x + 44, 172, 24, 3.5, fr, PAPER, INK)
            if len(lines) == 1:
                s += T(x + 10, 318, 22, lines[0], INK)
            else:
                s += T(x + 10, 296, 22, lines[0], INK) + T(x + 10, 318, 22, lines[1], INK)
    else:
        name, col, fr, lines = FL[which]
        s += '<rect x="18" y="90" width="264" height="250" fill="%s"/>' % col
        s += ring(212, 178, 58, 5, fr, PAPER, INK)
        if len(lines) == 1:
            s += T(30, 318, 56 if name == 'nimbu' else 52, name, INK)
        else:
            s += T(30, 278, 42, lines[0], INK) + T(30, 318, 42, lines[1], INK)
    s += '</g>'
    s += T(22, 366, 14, '3 flavours, 20 sticks' if which is None else '20 sticks', fg, w=500, ls=0, fam='Instrument Sans')
    s += T(22, 386, 9.5, 'net quantity [__ g], price [founder], incl. taxes', sub, w=400, ls=0, fam='Instrument Sans')
    s += T(22, 402, 9.5, 'FSSAI logo, licence no., batch, best before: back panel', sub, w=400, ls=0, fam='Instrument Sans')
    if dark:
        s += '<rect x="253" y="353" width="26" height="26" rx="2" fill="%s"/>' % PAPER
    s += '<rect x="256" y="356" width="20" height="20" fill="none" stroke="#0A7B2E" stroke-width="2"/><circle cx="266" cy="366" r="5.6" fill="#0A7B2E"/>'
    return s + '</svg>'

def V(fn):
    """Emit the four toggle variants of a carton-like element, hidden by CSS according to the toggles."""
    out = ''
    for d, dc in ((0, 'vl'), (1, 'vd')):
        for r, rc in ((1, 'mr'), (0, 'mw')):
            out += '<span class="%s %s">%s</span>' % (dc, rc, fn(d, r))
    return out

def Rv(fn):
    return ''.join('<span class="%s">%s</span>' % (c, fn(r)) for r, c in ((1, 'mr'), (0, 'mw')))

def sticks3(width=60, rots=(-4, 0, 4)):
    return Rv(lambda r: '<span class="sticks">%s</span>' % ''.join(stick(i, r, width, rots[i]) for i in range(3)))

def glass(kind):
    # simple flat glass illustrations for the ritual section, original SVG
    W = '<svg viewBox="0 0 200 200" class="rit" role="img" aria-label="%s" fill="none">'
    if kind == 1:
        return (W % 'a stick being torn open at the notch') + (
            '<g transform="rotate(-18 100 100)"><rect x="70" y="30" width="60" height="150" rx="3" fill="%s" stroke="%s" stroke-width="3"/>'
            '<path d="M70 62 H130" stroke="%s" stroke-width="3" stroke-dasharray="5 5"/><path d="M62 62 l8 -6 v12 z" fill="%s"/></g>'
            '<path d="M150 40 q18 -6 24 -22 M156 56 q22 0 34 -12" stroke="%s" stroke-width="3" stroke-linecap="round"/></svg>') % (YEL, INK, INK, INK, INK)
    if kind == 2:
        return (W % 'powder pouring from a stick into a glass with a 250 to 300 ml line') + (
            '<g transform="rotate(35 70 40)"><rect x="52" y="14" width="36" height="84" rx="3" fill="%s" stroke="%s" stroke-width="3"/></g>'
            '<path d="M104 78 L112 112" stroke="%s" stroke-width="3" stroke-dasharray="2 6" stroke-linecap="round"/>'
            '<path d="M62 100 H146 L136 188 H72 Z" stroke="%s" stroke-width="3" stroke-linejoin="round"/>'
            '<path d="M66 128 H142" stroke="%s" stroke-width="3" stroke-dasharray="4 4"/>'
            '<text x="112" y="120" font-family="Instrument Sans" font-size="10" fill="%s">250-300 ml</text></svg>') % (YEL, INK, INK, INK, INK, INK)
    return (W % 'a glass of mixed drink with a level ring') + (
        '<path d="M62 100 H146 L136 188 H72 Z" fill="%s" stroke="%s" stroke-width="3" stroke-linejoin="round"/>'
        '<path d="M65 122 H143 L136 188 H72 Z" fill="%s"/><path d="M62 100 H146 L136 188 H72 Z" stroke="%s" stroke-width="3" stroke-linejoin="round"/>'
        '<path d="M96 70 q-4 -10 4 -18 M112 70 q-4 -10 4 -18" stroke="%s" stroke-width="3" stroke-linecap="round"/></svg>') % ('#FFFFFF66', INK, YEL, INK, INK)

def ring_icon(frac=0, size=34):
    return '<svg viewBox="0 0 60 60" width="%d" aria-hidden="true">%s</svg>' % (size, ring(30, 30, 26, 4, frac, 'currentColor', 'currentColor')) if frac else \
           '<svg viewBox="0 0 60 60" width="%d" aria-hidden="true"><circle cx="30" cy="30" r="24" fill="none" stroke="currentColor" stroke-width="4"/></svg>' % size

CTA = 'Join the first batch'
def btn(label=CTA, cls=''):
    return '<button type="button" class="btn %s" data-mock>%s</button>' % (cls, label)

# ---------------------------------------------------------------- page
def hero_art():
    return ('<div class="art">'
            '<div class="art-sticks">%s</div><div class="art-box">%s</div></div>') % (
        Rv(lambda r: ''.join(stick(i, r, 74, (-6, 0, 5)[i], 's%d' % i) for i in range(3))),
        V(lambda d, r: carton(d, r, None, 300)))

def tile(bg, fg, title, body, art, foot):
    return '<article class="tile" style="background:%s;color:%s"><h3>%s</h3><p>%s</p><div class="tart">%s</div>%s</article>' % (bg, fg, title, body, art, foot)

html = '''<!doctype html>
<html lang="en" data-c="l" data-m="r">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>maximus home page concept</title>
<meta name="description" content="Local concept mock of the brand home page. Not live, nothing is sold.">
<meta name="robots" content="noindex,nofollow">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 60 60'%3E%3Ccircle cx='30' cy='30' r='24' fill='none' stroke='%2314201B' stroke-width='6'/%3E%3C/svg%3E">
<style>
@@FONTS@@
:root{--bg:#F6F1E7;--fg:#14201B;--mut:#4A4E46;--line:#14201B33;--soft:#EBE4D4;--yel:#F2D22E;--ora:#EE6A1F;--grn:#7BAE3F;
 --s0:17px;--s1:21px;--s2:27px;--s3:34px;--s4:43px;--s5:clamp(46px,8.4vw,92px)}
html[data-c="d"]{--bg:#14201B;--fg:#F6F1E7;--mut:#C4BFB2;--line:#F6F1E744;--soft:#1E2D27}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--fg);font:400 var(--s0)/1.55 "Instrument Sans",system-ui,sans-serif;overflow-x:hidden}
h1,h2,h3{font-family:"Bricolage Grotesque",system-ui,sans-serif;font-weight:700;letter-spacing:-.03em;line-height:1.02;margin:0}
p{margin:0 0 1em;max-width:60ch}
a{color:inherit}
:focus-visible{outline:3px solid #2B6BFF;outline-offset:3px;border-radius:4px}
.wrap{max-width:1200px;margin:0 auto;padding:0 20px}
.vl,.vd,.mr,.mw{display:contents}
html[data-c="l"] .vd,html[data-c="d"] .vl,html[data-m="r"] .mw,html[data-m="w"] .mr{display:none}
.dev{background:#2A2A2A;color:#fff;font:500 13px/1.2 system-ui,sans-serif;display:flex;flex-wrap:wrap;gap:6px 14px;justify-content:flex-end;align-items:center;padding:8px 12px}
.dev b{font-weight:700;letter-spacing:.02em}
.dev .grp{display:inline-flex;align-items:center;gap:6px}
.dev button{font:inherit;color:#fff;background:transparent;border:1px solid #ffffff88;border-radius:999px;padding:5px 11px;cursor:pointer;min-height:28px}
.dev button[aria-pressed="true"]{background:#fff;color:#111;border-color:#fff}
.ann{background:var(--fg);color:var(--bg);text-align:center;font-size:15px;padding:9px 16px}
.nav{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:14px 20px;max-width:1200px;margin:0 auto}
.nav nav{display:none;gap:28px;font-weight:500;font-size:16px}
.nav nav a{text-decoration:none}.nav nav a:hover{text-decoration:underline}
@media(min-width:900px){.nav nav{display:flex}}
.btn{font:600 16px/1 "Instrument Sans",system-ui,sans-serif;background:var(--fg);color:var(--bg);border:2px solid var(--fg);border-radius:999px;padding:16px 28px;cursor:pointer;min-height:48px}
.btn:hover{opacity:.88}
.btn.sm{padding:11px 20px;min-height:44px;font-size:15px}
.btn.o{background:transparent;color:inherit;border-color:currentColor}
.btn.on-dark{background:#F6F1E7;color:#14201B;border-color:#F6F1E7}
.btn[disabled]{opacity:.7;cursor:not-allowed}
.hero{display:grid;gap:8px;padding:28px 0 44px;align-items:center}
@media(min-width:900px){.hero{grid-template-columns:1.05fr 1fr;padding:56px 0 72px;gap:24px}}
.hero h1{font-size:var(--s5);line-height:.95;letter-spacing:-.045em;margin:0 0 20px}
.hero h1 span{display:block}
.hero .lede{font-size:var(--s1);line-height:1.4;max-width:30ch;margin-bottom:22px}
.bar{display:flex;max-width:280px;height:10px;margin:0 0 22px;border-radius:2px;overflow:hidden}.bar i{flex:1}
.fine{font-size:15px;color:var(--mut);margin:14px 0 0;max-width:46ch}
.art{position:relative;display:flex;justify-content:center;align-items:flex-end;min-height:360px;padding:10px 0}
.art-sticks{display:flex;gap:0;align-items:flex-end;margin-right:-24px;margin-bottom:-6px;position:relative;z-index:3}
.art-sticks .stick{margin-right:4px;filter:drop-shadow(0 10px 14px #0003)}
.art-box{position:relative;z-index:2}.art-box .carton{filter:drop-shadow(0 18px 22px #0004);max-width:100%;height:auto}
@media(max-width:520px){.art-box .carton{width:210px}.art-sticks .stick{width:44px}.art-sticks{margin-right:-14px}.art{min-height:300px}}
.btn{white-space:nowrap}
@media(max-width:520px){.nav .btn{padding:10px 14px;font-size:14px;min-height:44px}.nav svg{height:32px}.nav{padding:10px 16px}.hide-sm{display:none}}
section{padding:56px 0}
@media(min-width:900px){section{padding:84px 0}}
h2{font-size:clamp(34px,5.4vw,60px);margin-bottom:14px}
.sub{font-size:var(--s1);line-height:1.4;max-width:34ch;margin-bottom:36px}
.tiles{display:grid;gap:16px}
@media(min-width:900px){.tiles{grid-template-columns:repeat(3,1fr)}}
.tile{border-radius:14px;padding:26px 24px;display:flex;flex-direction:column;align-items:flex-start;min-height:520px}
.tile h3{font-size:var(--s3)}
.tile p{margin:10px 0 0;font-size:17px;max-width:30ch}
.tart{flex:1;display:flex;align-items:center;justify-content:center;width:100%;padding:18px 0;gap:10px}
.tart .carton{filter:drop-shadow(0 12px 16px #0003);max-width:100%;height:auto}
.sticks{display:inline-flex;gap:8px;align-items:flex-end}
.tile.soon{border:2px dashed var(--fg);background:transparent}
.loop{display:flex;gap:6px;align-items:center}
.flav{display:grid;gap:16px}
@media(min-width:700px){.flav{grid-template-columns:1fr 1fr}}
@media(min-width:1100px){.flav{grid-template-columns:repeat(4,1fr)}}
.fc{border-radius:14px;padding:22px 20px 24px;color:#14201B;display:flex;flex-direction:column;min-height:480px}
.fc .fart{flex:1;display:flex;justify-content:center;align-items:center;padding:12px 0}
.fc .fart .stick{filter:drop-shadow(0 12px 14px #0003)}
.fc h3{font-size:var(--s3);margin-bottom:6px}
.fc p{margin:0;font-size:17px}
.fc .brief{font-size:15px;margin-top:10px;opacity:.9}
.fc.vote{border:2px dashed var(--fg);background:transparent;color:var(--fg)}
.opts{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0 0}
.opt{font:600 15px/1 "Instrument Sans",system-ui,sans-serif;color:inherit;background:transparent;border:2px solid currentColor;border-radius:999px;padding:12px 16px;min-height:44px;cursor:pointer}
.opt[aria-pressed="true"]{background:var(--fg);color:var(--bg)}
@media(max-width:699px){.fc{min-height:0}.fc .fart .stick{width:84px}.fc .fart svg{width:84px}.tile{min-height:0}}
.ritual{background:var(--fg);color:var(--bg)}
.ritual .sub{color:var(--bg)}
.steps{display:grid;gap:28px;margin-top:8px}
@media(min-width:800px){.steps{grid-template-columns:repeat(3,1fr);gap:36px}}
.step{display:grid;grid-template-columns:110px 1fr;gap:16px;align-items:center}
@media(min-width:800px){.step{grid-template-columns:1fr;gap:10px}}
.rit{width:100%;max-width:210px;height:auto;background:#F6F1E7;border-radius:14px}
.step h3{font-size:var(--s2);margin-bottom:4px}
.step p{margin:0;font-size:17px}
.note{font-size:15px;margin-top:30px;opacity:.85;max-width:60ch}
.inside{display:grid;gap:36px}
@media(min-width:900px){.inside{grid-template-columns:1fr 1fr;gap:64px;align-items:start}}
.tag{display:inline-block;font:600 14px/1 "Instrument Sans",system-ui,sans-serif;background:var(--yel);color:#14201B;padding:7px 11px;border-radius:999px;margin-bottom:16px}
table{border-collapse:collapse;width:100%;font-size:18px}
th,td{text-align:left;padding:14px 0;border-bottom:1.5px solid var(--line);font-weight:500}
td:last-child{text-align:right;font-family:"Bricolage Grotesque";font-weight:700;font-size:24px}
caption{caption-side:top;text-align:left;font-size:15px;color:var(--mut);padding-bottom:10px}
.ingr{margin-top:22px;padding:18px;border:2px dashed var(--fg);border-radius:12px;font-size:16px}
.ingr b{display:block;margin-bottom:6px}
.facts{display:grid;gap:34px 40px}
@media(min-width:800px){.facts{grid-template-columns:1fr 1fr}}
.fact{display:grid;grid-template-columns:44px 1fr;gap:14px}
.fact h3{font-size:var(--s2);margin-bottom:8px}
.fact p{margin:0 0 10px;font-size:17px}
.pill{display:inline-block;font:600 13.5px/1 "Instrument Sans",system-ui,sans-serif;border:1.5px solid currentColor;border-radius:999px;padding:6px 10px}
.proof{border:2px dashed var(--fg);border-radius:14px;padding:44px 24px;text-align:center}
.proof h3{font-size:var(--s3);margin-bottom:10px}
.proof p{margin:0 auto;max-width:44ch;color:var(--mut)}
.faq{max-width:820px}
details{border-top:1.5px solid var(--line);padding:4px 0}
details:last-of-type{border-bottom:1.5px solid var(--line)}
summary{cursor:pointer;font:700 22px/1.25 "Bricolage Grotesque",system-ui,sans-serif;letter-spacing:-.02em;padding:18px 36px 18px 0;list-style:none;position:relative;min-height:48px}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";position:absolute;right:4px;top:14px;font-size:30px;font-weight:400}
details[open] summary::after{content:"\\2212"}
details .a{padding:0 0 20px;max-width:64ch}
details .a p{margin:0 0 .8em}
.terms{margin:0;padding-left:1.2em}.terms li{margin:4px 0}
footer{background:var(--soft);padding:56px 0 40px;margin-top:20px}
.fgrid{display:grid;gap:30px}
@media(min-width:800px){.fgrid{grid-template-columns:1.2fr 1fr 1fr 1fr}}
footer h4{font:700 17px/1.2 "Bricolage Grotesque",system-ui,sans-serif;margin:0 0 10px}
footer p,footer li{font-size:16px;color:var(--mut);margin:0 0 6px}
footer ul{list-style:none;margin:0;padding:0}
.legal{margin-top:34px;padding-top:20px;border-top:1.5px solid var(--line);font-size:15px;color:var(--mut);max-width:none}
.toast{position:fixed;left:50%;bottom:20px;transform:translateX(-50%) translateY(20px);background:#2A2A2A;color:#fff;font:500 15px/1.35 system-ui,sans-serif;padding:12px 18px;border-radius:10px;opacity:0;pointer-events:none;transition:.2s;max-width:calc(100vw - 32px);z-index:50}
.toast.on{opacity:1;transform:translateX(-50%)}
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
</style>
</head>
<body>

<div class="dev" role="group" aria-label="concept toggle">
 <b>concept toggle<span class="hide-sm"> (dev only, not part of the page)</span></b>
 <span class="grp">carton and page:
  <button type="button" data-set="c" data-v="l" aria-pressed="true">light paper</button>
  <button type="button" data-set="c" data-v="d" aria-pressed="false">dark ink</button></span>
 <span class="grp">logo:
  <button type="button" data-set="m" data-v="r" aria-pressed="true">ring and word</button>
  <button type="button" data-set="m" data-v="w" aria-pressed="false">word only</button></span>
</div>

<div class="ann">Pre-launch. Nothing is on sale yet. The first batch ships after our FSSAI licence, and you can get a full refund until it ships.</div>

<header class="nav">
 <a href="#top" aria-label="maximus, home">@@LOGO_NAV@@</a>
 <nav aria-label="Main"><a href="#flavours">Flavours</a><a href="#ritual">How to use</a><a href="#inside">What is inside</a><a href="#faq">Questions</a></nav>
 @@BTN_NAV@@
</header>

<main id="top">
<div class="wrap">
 <div class="hero">
  <div>
   <h1><span>Nimbu.</span><span>Orange.</span><span>Aam panna.</span></h1>
   <div class="bar" aria-hidden="true"><i style="background:#F2D22E"></i><i style="background:#EE6A1F"></i><i style="background:#7BAE3F"></i></div>
   <p class="lede">Made for people with somewhere to be. Three Indian flavours in a stick you carry.</p>
   @@BTN_HERO@@
   <p class="fine">Refundable until it ships. Price: [founder's call], including all taxes. Variety box of 20 sticks.</p>
  </div>
  @@HERO_ART@@
 </div>
</div>

<section id="ways"><div class="wrap">
 <h2>Three ways in</h2>
 <p class="sub">Start with the box, or stay with one flavour.</p>
 <div class="tiles">
  @@TILES@@
 </div>
</div></section>

<section id="flavours" style="padding-top:0"><div class="wrap">
 <h2>The first three, and a fourth you choose</h2>
 <p class="sub">Each flavour has its own colour and its own level in the ring.</p>
 <div class="flav">
  @@FLAVS@@
 </div>
</div></section>

<section id="ritual" class="ritual"><div class="wrap">
 <h2>One stick, one glass</h2>
 <p class="sub">Three steps, about half a minute.</p>
 <div class="steps">
  <div class="step">@@G1@@<div><h3>Tear</h3><p>Open the stick at the notch.</p></div></div>
  <div class="step">@@G2@@<div><h3>Pour</h3><p>Empty it into 250 to 300 ml of water.</p></div></div>
  <div class="step">@@G3@@<div><h3>Stir</h3><p>Stir until it clears, then drink.</p></div></div>
 </div>
 <p class="note">Usage only. The directions printed on the final pack are the ones to follow. Our dissolving target is in the section below and is not measured yet.</p>
</div></section>

<section id="inside"><div class="wrap">
 <h2>What is inside</h2>
 <p class="sub">The numbers go on the front of the box.</p>
 <div class="inside">
  <div>
   <span class="tag">Final values after formulation</span>
   <table>
    <caption>Per stick of [4 to 6 g]. Placeholders until the maker has formulated and tested.</caption>
    <tbody>
     <tr><th scope="row">Sodium</th><td>[mg]</td></tr>
     <tr><th scope="row">Potassium</th><td>[mg]</td></tr>
     <tr><th scope="row">Magnesium</th><td>[mg]</td></tr>
     <tr><th scope="row">Chloride</th><td>[mg]</td></tr>
     <tr><th scope="row">Total sugars</th><td>[g]</td></tr>
    </tbody>
   </table>
  </div>
  <div>
   <div class="ingr"><b>Ingredients</b>[Ingredient list, in descending order of weight, as the final formulation sets it. Wording checked against FSSAI labelling rules before it is shown.]</div>
   <div class="ingr"><b>Nutrition information</b>[Full table in the FSSAI format, from the maker's lab report.]</div>
  </div>
 </div>
</div></section>

<section id="different" style="padding-top:0"><div class="wrap">
 <h2>What we do differently</h2>
 <p class="sub">Product facts, and the targets we hold ourselves to.</p>
 <div class="facts">
  <div class="fact">@@R1@@<div><h3>Flavours from the Indian glass</h3><p>Nimbu and aam panna sit next to orange. The range starts from drinks you already know.</p><span class="pill">Fact: flavour set</span></div></div>
  <div class="fact">@@R2@@<div><h3>The numbers on the front</h3><p>Our aim is sodium, potassium and magnesium per stick printed on the front of the box, in the same size as the flavour name.</p><span class="pill">Aim, subject to the final label</span></div></div>
  <div class="fact">@@R3@@<div><h3>A matte stick</h3><p>A matte, soft-touch finish and a tear notch on both sides. Foil laminate, so it stays sealed on a courier route.</p><span class="pill">Spec target, judged on samples</span></div></div>
  <div class="fact">@@R4@@<div><h3>Made to dissolve fast</h3><p>Target: a glass that clears in about 30 seconds with a few stirs, in room-temperature water.</p><span class="pill">Target, not measured yet</span></div></div>
 </div>
</div></section>

<section id="proof" style="padding-top:0"><div class="wrap">
 <div class="proof"><h3>Real reviews after the first batch</h3><p>Nothing is shown here until it is real: no quotes, no ratings, no counts, no logos.</p></div>
</div></section>

<section id="faq" style="padding-top:0"><div class="wrap"><div class="faq">
 <h2>Questions</h2>
 <details open><summary>Do I pay today, and can I get my money back?</summary><div class="a">
  <p>[Founder to confirm: free first-batch list, or refundable pre-order payment.] Either way, these terms apply:</p>
  <ul class="terms"><li>Full refund on request, any time before your order ships.</li><li>Automatic full refund if we have not shipped by the ship date.</li><li>Refund to the original payment method within [x] days of the request or of the missed date.</li></ul></div></details>
 <details><summary>When will it ship?</summary><div class="a"><p>Ship date: [founder]. We sell and ship only after our FSSAI licence is issued, and the licence number will be printed on the pack and in the footer of this page. If the date moves, we tell you and you can ask for a refund.</p></div></details>
 <details><summary>Why join before it exists?</summary><div class="a"><p>The first batch is small and we make it to order. Joining holds your place in it. Nothing is hidden: the product is still being formulated, and the numbers above are placeholders until it is.</p></div></details>
 <details><summary>What is it, and who should check with a doctor first?</summary><div class="a"><p>A flavoured powder drink mix in single-serve sticks. It contains added salts, with exact amounts on the label. It is not a medicine and we make no health claims for it. If you follow a salt-restricted diet or have a medical condition, ask your doctor before using it. Final cautions follow the label.</p></div></details>
 <details><summary>Which flavours, and what is the fourth?</summary><div class="a"><p>Nimbu, orange and aam panna are the launch flavours. The fourth is jaljeera or tender coconut, decided by your vote and by what the maker can make well. Taste descriptions will come after our own taste panel.</p></div></details>
 <details><summary>Where do you deliver?</summary><div class="a"><p>Across India, by courier. [Delivery areas, courier and delivery time: founder to confirm.] Delivery charge, if any, is shown before you confirm, and prices include all taxes.</p></div></details>
</div></div></section>
</main>

<footer>
 <div class="wrap">
  <div class="fgrid">
   <div>@@LOGO_FOOT@@<p style="margin-top:12px">Flavoured drink mix in sticks. Pre-launch.</p></div>
   <div><h4>Seller</h4><ul><li>[Legal entity name]</li><li>[Registered address]</li><li>FSSAI licence no.: [pending, none yet]</li></ul></div>
   <div><h4>Grievance officer</h4><ul><li>[Name]</li><li>[Email]</li><li>[Phone and hours]</li></ul></div>
   <div><h4>Policies</h4><ul><li>[Terms of sale]</li><li>[Refund and shipping policy]</li><li>[Privacy policy]</li></ul></div>
  </div>
  <p class="legal">All prices are shown including all taxes. Price: [founder's call]. maximus is a working name, pending a trademark check. This page is a local concept mock: buttons do nothing, no data is collected, and nothing is on sale.</p>
 </div>
</footer>
<div class="toast" id="toast" role="status" aria-live="polite">Concept mock: this button does nothing yet.</div>

<script>
(function(){
 var root=document.documentElement,t=document.getElementById('toast'),tm;
 document.querySelectorAll('.dev button').forEach(function(b){
  b.addEventListener('click',function(){
   var k=b.getAttribute('data-set');root.setAttribute('data-'+k,b.getAttribute('data-v'));
   document.querySelectorAll('.dev button[data-set="'+k+'"]').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
  });
 });
 document.querySelectorAll('[data-mock]').forEach(function(b){
  b.addEventListener('click',function(){t.classList.add('on');clearTimeout(tm);tm=setTimeout(function(){t.classList.remove('on')},2200)});
 });
 document.querySelectorAll('.opt').forEach(function(b){
  b.addEventListener('click',function(){
   document.querySelectorAll('.opt').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
   t.textContent='Concept mock: votes are not recorded.';t.classList.add('on');clearTimeout(tm);tm=setTimeout(function(){t.classList.remove('on')},2200);
  });
 });
})();
</script>
</body>
</html>
'''

# tiles
tiles = ''
tiles += tile(INK, PAPER, 'The variety box', '20 sticks, all three flavours. The place to start.',
              Rv(lambda r: carton(0, r, None, 230)), btn(CTA, 'on-dark'))
tiles += tile(YEL, INK, 'One flavour', '20 sticks of nimbu, orange or aam panna.',
              V(lambda d, r: carton(d, r, 0, 190)), btn(CTA))
tiles += ('<article class="tile soon"><h3>Subscribe</h3><p>A box on repeat, once the first batch has shipped.</p>'
          '<div class="tart"><div class="loop">%s%s%s</div></div>'
          '<button type="button" class="btn o" disabled>Coming later</button></article>') % (
    ring_icon(1/3, 64), ring_icon(2/3, 64), ring_icon(1, 64))

flavs = ''
meta = [
 ('nimbu', YEL, 'Lime-lemon, with an optional black-salt note.', 'Flavour brief. Taste notes come after our panel.'),
 ('orange', ORA, 'Orange, kept light.', 'Flavour brief. Taste notes come after our panel.'),
 ('aam panna', GRN, 'Raw mango, cumin, black salt.', 'Flavour brief. Taste notes come after our panel.'),
]
for i, (nm, col, line, br) in enumerate(meta):
    flavs += '<article class="fc" style="background:%s"><div class="fart">%s</div><h3>%s</h3><p>%s</p><p class="brief">%s</p></article>' % (
        col, Rv(lambda r, i=i: stick(i, r, 124, (-3, 0, 3)[i])), nm, line, br)
flavs += ('<article class="fc vote"><div class="fart"><svg viewBox="0 0 90 300" width="92" role="img" aria-label="empty stick: the fourth flavour is open">'
          '<rect x="2" y="2" width="86" height="296" rx="3" fill="#E9E2D2" fill-opacity=".5" stroke="currentColor" stroke-width="3" stroke-dasharray="7 6"/>'
          + ring(45, 140, 27, 3.5, .5, 'currentColor', 'currentColor').replace('fill="currentColor"/></g>', 'fill="currentColor" fill-opacity=".25"/></g>') +
          '<text x="9" y="284" font-family="Bricolage Grotesque" font-weight="700" font-size="15" fill="currentColor">you vote</text></svg></div>'
          '<h3>The fourth</h3><p>Jaljeera or tender coconut. You decide.</p>'
          '<div class="opts"><button type="button" class="opt" aria-pressed="false">Jaljeera</button><button type="button" class="opt" aria-pressed="false">Tender coconut</button></div></article>')

html = html.replace('@@FONTS@@', FONTS)
html = html.replace('@@LOGO_NAV@@', Rv(lambda r: wordmark(r, 40)))
html = html.replace('@@LOGO_FOOT@@', Rv(lambda r: wordmark(r, 40)))
html = html.replace('@@BTN_NAV@@', btn(CTA, 'sm'))
html = html.replace('@@BTN_HERO@@', btn(CTA))
html = html.replace('@@HERO_ART@@', hero_art())
html = html.replace('@@TILES@@', tiles)
html = html.replace('@@FLAVS@@', flavs)
html = html.replace('@@G1@@', glass(1)).replace('@@G2@@', glass(2)).replace('@@G3@@', glass(3))
for i in range(1, 5):
    html = html.replace('@@R%d@@' % i, ring_icon(0, 44))
assert '@@' not in html
(ROOT / 'index.html').write_text(html)
print('written', len(html))
