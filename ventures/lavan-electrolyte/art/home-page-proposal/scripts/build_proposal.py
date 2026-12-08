"""Builds proposal.html (INTERNAL CONCEPT, DRAFT pending founder approval). Usage: python -I build_proposal.py"""
import os, html
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
R = 'renders/web/'; I = 'img/'; ST = '../stock/web/'
IMG = {
 'H1': (R + 'H1_hero-open-box-16x9_render.webp', 'Render', 'H1 hero, open carton on a desk (new, 2026-12-08)'),
 'H1m': (R + 'H1m_hero-open-box-4x5_render.webp', 'Render', 'H1m hero, mobile 4:5 (new)'),
 'H2': (R + 'H2_flavour-sticks-flatlay-1x1_render.webp', 'Render', 'H2 three sticks, top down (new)'),
 'A1': (I + 'A1_hero-3q_render_nocap.webp', 'Render', 'Pack A, A1 nimbu 3/4'),
 'A2': (I + 'A2_back-panel_render_nocap.webp', 'Render', 'Pack A, A2 back panel (dummy label values)'),
 'A3': (I + 'A3_open-box-tracker_render_nocap.webp', 'Render', 'Pack A, A3 open box and lid tracker'),
 'A4': (I + 'A4_flavour-trio_render_nocap.webp', 'Render', 'Pack A, A4 flavour trio'),
 'A5': (I + 'A5_desk-window_render_nocap.webp', 'Render', 'Pack A, A5 desk by a window'),
 'S1': (ST + 'S1-window-light-desks_unsplash-YlEqSFHPP-o.webp', 'Stock', 'Unsplash, Andrew Bright, Unsplash License, logged; mood only'),
 'S2': (ST + 'S2-auto-rickshaw-street_unsplash-A4JglWJ5EEs.webp', 'Stock', 'Unsplash, logged row S2; mood only, never beside the product'),
 'S4t': (ST + 'S4-steel-tumbler_unsplash-R5sKLazxPgo.webp', 'Stock', 'Unsplash, logged row S4; mood only'),
}
def fig(k, cls=''):
    src, kind, note = IMG[k]
    return f'<figure class="th {cls}"><img src="{src}" alt="{html.escape(kind + ": " + note)}" loading="lazy"><figcaption><b class="k-{kind.lower()}">{kind}</b> {html.escape(note)}</figcaption></figure>'
def planned(title, note, kind='AI, internal only'):
    return f'<figure class="th plan"><div class="pl"><b>{html.escape(kind)}</b><span>{html.escape(title)}</span></div><figcaption>{html.escape(note)}</figcaption></figure>'

# --- wireframe-to-mood: each section drawn as a mini page with the planned image in place
def wf_desk(kind, imgs):
    a = imgs
    if kind == 'fullbleed':  return f'<div class="wd fb" style="background-image:url({IMG[a[0]][0]})"><i class="t t1"></i><i class="t t2"></i><i class="t t3 s"></i><i class="b"></i></div>'
    if kind == 'strip':      return '<div class="wd strip"><i class="t s"></i><i class="t s"></i><i class="t s"></i><i class="t s"></i><i class="t s"></i></div>'
    if kind == 'split7':     return f'<div class="wd g"><div class="im" style="grid-column:1/8;background-image:url({IMG[a[0]][0]})"></div><div class="tx" style="grid-column:9/13"><i class="t big"></i><i class="t"></i><i class="t s"></i><i class="dots"></i></div></div>'
    if kind == 'flatlay':    return f'<div class="wd g"><div class="im sq" style="grid-column:1/7;background-image:url({IMG[a[0]][0]})"></div><div class="tx" style="grid-column:8/13"><i class="t"></i><i class="t s"></i><i class="t"></i><i class="t s"></i><i class="t"></i><i class="t s"></i></div></div>'
    if kind == 'pair':       return f'<div class="wd g"><div class="tx" style="grid-column:1/4"><i class="t"></i><i class="t s"></i></div><div class="im" style="grid-column:4/8;background-image:url({IMG[a[0]][0]})"></div><div class="im" style="grid-column:8/13;background-image:url({IMG[a[1]][0]})"></div></div>'
    if kind == 'line':       return f'<div class="wd g"><div class="tx" style="grid-column:1/10"><i class="t xl"></i></div><div class="im" style="grid-column:10/13;background-image:url({IMG[a[0]][0]})"></div></div>'
    if kind == 'inside':     return f'<div class="wd g"><div class="im" style="grid-column:1/6;background-image:url({IMG[a[0]][0]})"></div><div class="tx" style="grid-column:7/13"><i class="t big"></i><i class="row"></i><i class="row"></i><i class="row"></i><i class="t s"></i></div></div>'
    if kind == 'offer':      return f'<div class="wd g"><div class="im" style="grid-column:1/6;background-image:url({IMG[a[0]][0]})"></div><div class="tx" style="grid-column:7/12"><i class="t"></i><i class="chips"></i><i class="b"></i><i class="t s"></i><i class="t s"></i></div></div>'
    if kind == 'faq':        return '<div class="wd g"><div class="tx" style="grid-column:1/5"><i class="t"></i></div><div class="tx" style="grid-column:6/13"><i class="row"></i><i class="row"></i><i class="row"></i><i class="row"></i><i class="row"></i></div></div>'
    if kind == 'footer':     return '<div class="wd foot"><i class="wm"></i><i class="t s"></i><i class="t s"></i></div>'
def wf_mob(kind, imgs):
    a = imgs
    im = lambda k, r='4/5': f'<div class="im" style="aspect-ratio:{r};background-image:url({IMG[k][0]})"></div>'
    T = '<i class="t"></i><i class="t s"></i>'
    m = {
      'fullbleed': lambda: f'<div class="im ov" style="aspect-ratio:4/5;background-image:url({IMG[a[-1]][0]})"><i class="t t1"></i><i class="t t2"></i></div><i class="t s"></i><i class="t s"></i><i class="b"></i>',
      'strip': lambda: '<i class="t s"></i><i class="t s"></i><i class="t s"></i>',
      'split7': lambda: im(a[0]) + '<i class="t big"></i>' + T + '<i class="dots"></i>',
      'flatlay': lambda: im(a[0], '1/1') + T + T,
      'pair': lambda: T + im(a[1], '16/10') + im(a[0], '4/5'),
      'line': lambda: '<i class="t xl"></i><i class="t xl"></i>' + im(a[0], '1/1'),
      'inside': lambda: '<i class="t big"></i><i class="row"></i><i class="row"></i><i class="row"></i>' + im(a[0]),
      'offer': lambda: im(a[0], '1/1') + '<i class="chips"></i><i class="b"></i><i class="t s"></i>',
      'faq': lambda: '<i class="t"></i><i class="row"></i><i class="row"></i><i class="row"></i>',
      'footer': lambda: '<i class="wm"></i><i class="t s"></i>',
    }[kind]()
    return f'<div class="wm-m {"dark" if kind=="footer" else ""}">{m}</div>'

SECTIONS = [
 ('Hero', 'fullbleed', ['H1', 'H1m'], 'Full-bleed render of the open carton on a desk. Headline on the calm wall, price and one CTA. On mobile: product, price incl. taxes and CTA all above the fold.',
  [fig('H1'), fig('H1m')], 'Padding: none (image to the edges). Desktop headline 89.76 px; mobile 50.52 px.'),
 ('Fact strip', 'strip', [], 'Five checkable facts in one line, type only: 30 sticks, 5 g a stick, 250 ml of water, 3 flavours, ships after our FSSAI licence. Type alone is stronger here: these are numbers, not a mood.',
  [], 'Padding 24 px. No icons, no separators: spacing does the work.'),
 ('The month in a box (the memorable thing)', 'split7', ['A3'], 'Open carton with its 30-dot lid, big "30" set at 212 px, a row of 30 dots echoing the lid. Tear-off front and hinged lid labelled as a concept.',
  [fig('A3')], 'Padding 120 top, 96 bottom. Mobile: image first, then the number.'),
 ('Three flavours', 'flatlay', ['H2'], 'The three sticks top down, then one row per flavour: name, colour chip, and one line on taste.',
  [fig('H2'), fig('A4')], 'A4 is the alternate if the founder prefers cartons over sticks here. Padding 96 / 96.'),
 ('Where it goes', 'pair', ['S1', 'A5'], 'Editorial pair: a mood photograph of a sunlit desk, and the desk render. One line: a stick weighs 5 g and fits a shirt pocket. Planned AI shot S07 (a person working at a desk) replaces the stock frame in the concept only.',
  [fig('S1'), fig('A5'), planned('S07 working at a desk (founder kit)', 'Run by the founder in Gemini; internal concept only, never public or in ads. Stand-in until then: S1.')], 'Stock never touches or sits inside the product frame; separate frames with a 24 px gutter.'),
 ('How you take it', 'line', ['A1'], 'One big line, "Tear. 250 ml. Stir.", with a small detail render. Type is stronger than a three-icon strip for a three-word ritual.',
  [fig('A1'), planned('H3 macro: tear notch and powder (pack A stick)', 'New render after approval; the older R3 macro shows the superseded stick art.', 'Render, to make')], 'Padding 160 / 64 (the one place the page breathes).'),
 ("What's inside", 'inside', ['A2'], 'Back panel render beside the numbers that matter, in tabular figures, with the full ingredient list in plain words. Values marked as draft targets until the lab report.',
  [fig('A2')], 'Taken from direction B. Padding 96 / 120.'),
 ('Pre-order', 'offer', ['A1'], 'Nimbu carton 3/4, flavour picker as three chips, price incl. taxes, one CTA, and the pre-order terms in full beside the button: ship date, refund on request until it ships, automatic refund if late, refund timeline.',
  [fig('A1')], 'Ship date and refund days: founder input (quality bar W19). Padding 96 / 96.'),
 ('Questions', 'faq', [], 'Accordion, type only: what is in a stick, how much water, one flavour per carton, when it ships, refunds, who makes it and the FSSAI licence.',
  [], 'Heading left in 4 columns, questions right in 8. Padding 96 / 96.'),
 ('Footer', 'footer', [], 'Ink ground, the wordmark set very large as a band, then seller name and address, grievance officer, FSSAI licence number once issued, policies.',
  [], 'The only dark section on the page.'),
]

rows = []
for i, (name, kind, imgs, what, figs, note) in enumerate(SECTIONS, 1):
    rows.append(f'''<section class="sec"><div class="sec-h"><span class="n">{i}</span><h3>{html.escape(name)}</h3></div>
<div class="sec-b"><div class="wfs"><div><p class="lab">1366</p>{wf_desk(kind, imgs)}</div><div><p class="lab">390</p>{wf_mob(kind, imgs)}</div></div>
<div class="imgs">{"".join(figs) if figs else '<p class="typeonly">Type only, by design.</p>'}</div></div>
<p class="what">{html.escape(what)}</p><details><summary>Layout notes</summary><p>{html.escape(note)}</p></details></section>''')

RUB = [  # dim, ours now, median, top (Graza), target, projected A
 ('d1 Imagery', 0, 3, 5, 4, 4), ('d2 Type', 3, 3, 5, 4, 4), ('d3 Layout', 2, 3, 5, 4, 4), ('d4 Colour', 3, 3, 4, 4, 4),
 ('d5 Motion', 4, 2, 2, 4, 4), ('d6 Copy', 3, 3, 5, 4, 4), ('d7 Proof', 2, 3, 4, 4, 3), ('d8 Product', 2, 4, 3, 5, 5),
 ('d9 Conversion', 1, 3, 2, 4, 4), ('d10 Distinct', 2, 3, 5, 5, 4)]
def bar(v, c): return f'<span class="bar" style="width:{v*20}%;background:{c}"></span>'
rub = ''.join(f'<tr><th>{d}</th><td>{o}</td><td>{m}</td><td>{t}</td><td>{g}</td><td class="pa"><b>{p}</b>{bar(p, "#14201B")}</td></tr>' for d, o, m, t, g, p in RUB)
tot = [sum(r[k] for r in RUB) for k in range(1, 6)]
rub += f'<tr class="tot"><th>Total /50</th><td>{tot[0]}</td><td>30</td><td>40</td><td>42</td><td class="pa"><b>{tot[4]}</b></td></tr>'

MARK = '<svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><circle cx="10" cy="10" r="8.6" fill="none" stroke="#14201B" stroke-width="2.2"/><path d="M1.4 10a8.6 8.6 0 0 1 17.2 0z" fill="#14201B"/></svg>'
CSS = open(os.path.join(HERE, 'proposal.css')).read()
out = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lavan home page: design proposal (internal concept, draft)</title><style>{CSS}</style></head><body>
<header class="doc-h"><div><p class="kicker">{MARK} maximus (placeholder name) home page</p><h1>Design proposal, for your yes or redirect before any code</h1>
<p class="status">Internal concept, DRAFT, 2026-12-08. Every product image is a <b>render</b> of the planned pack A, not a photograph. Price shown is the founder's working price. Label values are dummies.</p></div></header>

<section class="block"><h2>1. Pick a direction</h2>
<div class="dirs">
<article class="dir rec"><h3>A. Desk Ledger <em>recommended</em></h3><p class="one">Memorable thing: the month in a box. Thirty sticks, a lid with thirty dots.</p>
<div class="pair"><img src="comps/comp-a_hero_desktop.png" alt="Comp A hero at 1366 wide" class="d"><img src="comps/comp-a_hero_mobile.png" alt="Comp A hero at 390 wide" class="m"></div>
<img src="comps/comp-a_mid_desktop.png" alt="Comp A mid-page section, the month in a box, at 1366 wide" class="d full">
<details><summary>Why A</summary><p>It leads with the one thing no rival has: a carton that becomes a desk dispenser and counts the month. The headline is specific to our pack and would be false on Humantra's or HydraSalt's page. Type is the round-6 pack pair, so site and carton speak with one voice.</p></details></article>
<article class="dir"><h3>B. Flavour Code</h3><p class="one">Memorable thing: three flavours, read by how full the ring is.</p>
<div class="pair"><img src="comps/comp-b_hero_desktop.png" alt="Comp B hero at 1366 wide" class="d"><img src="comps/comp-b_hero_mobile.png" alt="Comp B hero at 390 wide" class="m"></div>
<img src="comps/comp-b_mid_desktop.png" alt="Comp B mid-page section, what's inside, at 1366 wide" class="d full">
<details><summary>Why not B as the lead</summary><p>Louder and more poster-like (condensed type), but it leads with flavour names, which every electrolyte brand does, and the sticks read small on a phone. Its "Read the back before the front" section is the strongest proof section we have, so the full page below takes it into A.</p></details></article>
</div>
<details class="more"><summary>Mobile mid-page sections</summary><div class="pair3"><img src="comps/comp-a_mid_mobile.png" alt="Comp A mid section at 390"><img src="comps/comp-b_mid_mobile.png" alt="Comp B mid section at 390"></div></details>
</section>

<section class="block"><h2>2. The full page, section by section</h2><p class="intro">Direction A, with B's "What's inside". Each row: the layout at 1366 and 390 with the planned image in place, then the images themselves.</p>
{''.join(rows)}
</section>

<section class="block"><h2>3. Type: three pairings on the real hero line</h2>
<div class="spec3">
<div class="sp rec"><p class="sp-h">P1 Bricolage Grotesque + Instrument Sans <em>recommended</em></p><p class="s1">Thirty sticks. A&nbsp;month, marked&nbsp;off.</p><p class="sb">Sodium, potassium and magnesium in nimbu, orange or aam panna. <span class="num">₹2,100</span> for 30 sticks.</p><p class="why">Already on the carton. One voice for pack and page.</p></div>
<div class="sp"><p class="sp-h">P2 Bricolage Condensed + Instrument Sans</p><p class="s2">Thirty sticks. A&nbsp;month, marked&nbsp;off.</p><p class="sb">Sodium, potassium and magnesium in nimbu, orange or aam panna. <span class="num c">₹2,100</span> for 30 sticks.</p><p class="why">Louder, poster-like. Same family, so still on-brand; reads more sports-label at size.</p></div>
<div class="sp"><p class="sp-h">P3 Instrument Serif + Instrument Sans</p><p class="s3">Thirty sticks. A&nbsp;month, marked&nbsp;off.</p><p class="sb">Sodium, potassium and magnesium in nimbu, orange or aam panna. <span class="num">₹2,100</span> for 30 sticks.</p><p class="why">Quiet and editorial, but a serif on light paper is the commonest "AI page" look, and the carton is not set in it.</p></div>
</div>
<details><summary>Scale, weights, licences</summary><p>Modular scale 1.333 from 16 px: 12, 16, 21.33, 28.43, 37.9, 50.52, 67.34, 89.76, 119.66, 159.5, 212.6. Desktop hero 89.76 px (5.6x body), mobile 50.52 px (3.2x). Display tracking -3%, line-height 0.98; body 16 px, line-height 1.5, measure under 75 characters. Weights loaded: Bricolage 600, 700, 800 (one variable file) and Instrument Sans 400 to 600. Both SIL Open Font Licence 1.1, self-hosted WOFF2. Instrument Sans has no rupee sign, so every price and number is set in Bricolage with tabular lining figures.</p></details>
</section>

<section class="block"><h2>4. Buttons</h2>
<div class="btns">
<div class="bo rec"><a class="b-sq">Pre-order for <span class="num">₹2,100</span></a><p>Square, 2 px corners <em>recommended</em>: the carton's own corner.</p></div>
<div class="bo"><a class="b-pill">Pre-order for <span class="num">₹2,100</span></a><p>Pill: the default on most DTC pages, ours included today.</p></div>
<div class="bo"><a class="b-tab">Pre-order for <span class="num">₹2,100</span></a><p>Thumb tab: the carton's tear tab cut into the top edge. Charming, but a second memorable thing competing with the lid.</p></div>
</div></section>

<section class="block"><h2>5. Colour</h2>
<div class="sw"><div style="background:#ECEAE4"><b>Stone</b>#ECEAE4 page ground</div><div style="background:#14201B;color:#F6F1E7"><b>Ink</b>#14201B text, buttons, footer</div><div style="background:#F6F1E7"><b>Paper</b>#F6F1E7 the carton only</div><div style="background:#4A4E46;color:#F6F1E7"><b>Muted</b>#4A4E46 fine print</div><div style="background:#F2D22E"><b>Nimbu</b>#F2D22E</div><div style="background:#EE6A1F"><b>Orange</b>#EE6A1F</div><div style="background:#7BAE3F"><b>Aam panna</b>#7BAE3F</div></div>
<p class="intro">Flavour colours appear on the pack and in flavour chips only, never as washes over photographs or section grounds. Ink on every flavour colour passes AA; paper on orange does not, so no white text on orange.</p></section>

<section class="block"><h2>6. Where this lands on the benchmark</h2>
<table class="rub"><thead><tr><th></th><th>Ours today</th><th>Median of 9</th><th>Top (Graza)</th><th>Bar to sign off</th><th>Proposal A (my projection)</th></tr></thead><tbody>{rub}</tbody></table>
<details><summary>How to read this</summary><p>Ours today, the median and Graza are from the 2026-12-07 benchmark (primary scorer). The last column is my projection for a page built from this proposal, not a score: no blind second scorer has seen it, and nothing is built. Proof (d7) stays at 3 until lab values replace the draft targets. Imagery reaches 5 only with real photographs of a real sample. The human blind tier test (quality bar W20) is the real gate and has not been run.</p></details>
</section>

<section class="block q"><h2>7. Five questions for you</h2><ol>
<li><b>Direction:</b> A (month in a box) or B (flavour code)? <span class="rec">I recommend A, with B's "What's inside".</span></li>
<li><b>Buttons:</b> square, pill or thumb tab? <span class="rec">Square, 2 px corners.</span></li>
<li><b>Type:</b> P1, P2 or P3? <span class="rec">P1, the pair already on the carton.</span></li>
<li><b>Printed mock-up:</b> OK to spend about ₹2,000 to ₹5,000 on a printed carton and a few filled sticks, shot on a phone in daylight? <span class="rec">Yes. It is the only route to real product photos before a factory sample, and it tests the tear-off front.</span></li>
<li><b>Hero line:</b> "Thirty sticks. A month, marked off." OK to lead with the lid tracker, before the food-law check of "mark one each day"? <span class="rec">Yes for the concept; the food-law professional clears the wording before anything is public.</span></li>
</ol></section>
<footer class="doc-f"><p>Files: comps/ (PNG), renders/ (new renders H1, H1m, H2), page-spec-draft.md. Nothing here is published, built or shared.</p></footer>
</body></html>'''
open(os.path.join(ROOT, 'proposal.html'), 'w').write(out)
print('wrote proposal.html', len(out))
