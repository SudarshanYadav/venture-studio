"""Benchmark scoring: merges primary (art director) scores, the blind second scorer's CSV,
the motion probe (d5) and the photo-coverage probe; writes ../scores.csv and calc/summary.txt.
Run: python3 -I score.py  (from anywhere; paths are relative to this file)
Screens cited are in ../screens/. 'd' = 1366x768, 'm' = 390x844.
"""
import csv, json, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__))
J = lambda f: json.load(open(os.path.join(H, f)))

SITES = {  # slug: (brand, url)
    'ours': ('Lavan / maximus (current page)', 'ventures/lavan-electrolyte/landing/index.html'),
    'humantra': ('Humantra', 'https://gethumantra.com/'),
    'hydrasalt': ('HydraSalt (Wellbeing Nutrition)', 'https://wellbeingnutrition.com/collections/hydrasalt'),
    'liquidiv': ('Liquid I.V.', 'https://www.liquid-iv.com/'),
    'olipop': ('Olipop', 'https://drinkolipop.com/'),
    'graza': ('Graza', 'https://www.graza.co/'),
    'athletic': ('Athletic Brewing', 'https://athleticbrewing.com/'),
    'minimalist': ('Minimalist', 'https://beminimalist.co/'),
    'wholetruth': ('The Whole Truth', 'https://thewholetruthfoods.com/'),
    'sleepyowl': ('Sleepy Owl', 'https://sleepyowl.co/'),
}
DIMS = ['d1 imagery', 'd2 type', 'd3 layout', 'd4 colour', 'd5 motion', 'd6 copy', 'd7 proof', 'd8 product', 'd9 conversion', 'd10 distinct']

# Primary scores (d5 filled from the probe). Each reason cites the screenshot it rests on.
P = {
 'ours': ([0, 3, 2, 3, None, 3, 2, 2, 1, 2], {
   1: '0% photo in first 3 viewports (d and m); flat SVG carton and sticks only (ours-d-top, ours-d-full)',
   2: 'Bricolage at about 80px desktop hero reads confident but generic-startup; good hierarchy (ours-d-top)',
   3: 'card-row repeated 3 times (ways in, flavours, differences) plus dashed boxes (ours-d-full)',
   4: 'flavour colour trio is coherent; cream paper plus ink is a known generated-page cluster (ours-d-top)',
   6: '"Nimbu. Orange. Aam panna." fails swap test (good) but states flavours, not an outcome (ours-m-top)',
   7: 'honest "no reviews until real" but [mg] and [founder\'s call] placeholders where proof should be (ours-d-full)',
   8: 'drawn carton legible on desktop; on mobile it starts below the fold (ours-m-top)',
   9: 'mobile hero: CTA yes, price "[founder\'s call]", product below fold, dev toggle on top (ours-m-top)',
   10: 'level-ring idea exists but the page reads template; nothing memorable at a glance (ours-d-full)'}),
 'humantra': ([3, 3, 3, 3, None, 2, 2, 4, 3, 2], {
   1: 'studio packshot carton plus glass bottle on blue sweep; few in-context shots (humantra-d-top, humantra-m-full)',
   2: 'condensed caps nav and buttons have character; hero line in a light generic sans (humantra-d-top)',
   3: 'standard shop stack: hero, tiles, starter pack, reviews, FAQ (humantra-m-full)',
   4: 'cyan plus navy held consistently (humantra-m-full)',
   6: 'seasonal "Dubai, this ones for you." (typo) and "daily mantra" are swappable (humantra-d-top)',
   7: '1,000,000+ customers, stars, press quote making a hydration comparison: generic and claim-heavy (humantra-m-full)',
   8: 'carton front legible in hero on mobile (humantra-m-top)',
   9: 'CTA above fold; price not; geo pop-up covers the fold (humantra-m-top)',
   10: 'promo-led with pop-ups; logo-hidden it could be several brands (humantra-m-top)'}),
 'hydrasalt': ([1, 1, 1, 2, None, 1, 1, 3, 3, 1], {
   1: '22-30% photo, all white-ground pack cut-outs in a grid (hydrasalt-d-top)',
   2: 'centred generic sans, 26px mobile H1 (hydrasalt-m-top)',
   3: 'collection grid then an SEO text wall and long FAQ (hydrasalt-d-full)',
   4: 'white plus per-flavour pack colours, no page palette (hydrasalt-d-full)',
   6: 'SEO headline "Instant Hydration - Try Our Best Electrolyte..." (hydrasalt-d-top)',
   7: 'stars plus performance and recovery claims; nothing checkable designed in (hydrasalt-d-full)',
   8: 'packs visible but small cut-outs (hydrasalt-m-top)',
   9: 'products and prices reachable in first scroll; generic (hydrasalt-m-full)',
   10: 'marketplace look (hydrasalt-d-full)'}),
 'liquidiv': ([3, 3, 3, 3, None, 2, 2, 4, 3, 2], {
   1: '61-63% photo but studio composites with CGI fruit; little real context (liquidiv-d-top, liquidiv-d-full)',
   2: 'condensed caps display, loud and consistent (liquidiv-d-top)',
   3: 'banner, product row, banner, product row (liquidiv-d-full)',
   4: 'brand blue owned throughout (liquidiv-d-full)',
   6: 'promo headline "Sugar-free hydration for every holiday plan" (liquidiv-d-top)',
   7: 'impact section is real, product proof generic (liquidiv-d-full)',
   8: 'sticks large and legible in mobile hero (liquidiv-m-top)',
   9: 'CTA above fold, no price (liquidiv-m-top)',
   10: 'promo template; fruit-splash cliché (liquidiv-d-top)'}),
 'olipop': ([3, 4, 4, 4, None, 3, 3, 4, 3, 4], {
   1: '60% raster but the hero is illustration; can shots in set-built colour scenes; one real person (olipop-d-full)',
   2: 'chunky custom serif display, warm and ownable (olipop-d-top)',
   3: 'split hero, can rail, full-bleed product, quote band, image split: varied (olipop-d-full)',
   4: 'many colours yet each tied to a flavour; disciplined (olipop-d-full)',
   6: 'BOGO hero is promo; "gently sweet and creamy" is specific (olipop-d-full)',
   7: '"9g fiber" badges designed into the imagery; store logos (olipop-d-full)',
   8: 'cans large and legible on mobile (olipop-m-top)',
   9: 'CTA, no price (olipop-m-top)',
   10: 'recognisable with logo hidden (olipop-d-full)'}),
 'graza': ([5, 5, 5, 4, None, 5, 4, 3, 2, 5], {
   1: 'full-bleed in-context kitchen footage with hands; owned art direction; UGC grid (graza-d-top, graza-d-full)',
   2: 'condensed Garamond display at 72-120px plus typewriter labels; giant wordmark (graza-d-full)',
   3: 'full-bleed, split, illustration interludes, wordmark band, photo grid: no two alike (graza-d-full)',
   4: 'cream, olive, lime; cream is a cluster tell but owned through the pack (graza-d-full)',
   6: '"Olive oil so fresh, you can taste it."; products named Drizzle / Sizzle / Frizzle (graza-d-full)',
   7: 'harvest origin and season stated in a strip; specific and checkable (graza-d-full)',
   8: 'desktop hero shows product in use; mobile hero crop loses the pack (graza-m-top)',
   9: 'mobile hero: CTA only, no price, product not legible (graza-m-top)',
   10: 'unmistakable; one idea (squeeze-bottle kitchen honesty), quiet elsewhere (graza-d-full)'}),
 'athletic': ([4, 3, 3, 3, None, 3, 3, 5, 3, 3], {
   1: 'studio-lit can plus poured glass with condensation; real-people lifestyle (athletic-d-top, athletic-d-full)',
   2: 'Barlow Condensed caps: common, competent (athletic-d-top)',
   3: 'colour-block sections, some variety, template feel (athletic-d-full)',
   4: 'teal, yellow, navy; busy (athletic-d-full)',
   6: '"Fit for all times" swappable; "All the taste. None of the tradeoffs." better (athletic-d-full)',
   7: 'review and award counts, real but generic (athletic-d-top)',
   8: 'can and glass huge and legible on mobile (athletic-m-top)',
   9: 'CTA above fold, no price (athletic-m-top)',
   10: 'polished but category-standard (athletic-d-full)'}),
 'minimalist': ([3, 2, 2, 3, None, 4, 4, 4, 3, 3], {
   1: 'clinical white studio packshots and model portraits in carousels (minimalist-d-top)',
   2: 'small generic sans headlines (minimalist-d-top)',
   3: 'product row after product row (minimalist-d-full)',
   4: 'white and black clinical, consistent with pack (minimalist-d-full)',
   6: 'active and % in product names ("2.5% Lip Mask") (minimalist-d-full)',
   7: 'percentages, "in-vivo tested", verified-buyer quotes (minimalist-d-top)',
   8: 'packs legible on mobile (minimalist-m-top)',
   9: 'CTA above fold, no price in hero (minimalist-m-top)',
   10: 'the % naming is memorable; site itself is plain (minimalist-d-full)'}),
 'wholetruth': ([2, 4, 4, 3, None, 5, 4, 2, 2, 4], {
   1: '32-38% photo; cut-out packs and small team photos (wholetruth-d-full)',
   2: 'heavy condensed display plus mono plus handwriting notes: a voice (wholetruth-d-top)',
   3: 'editorial, annotated, varied structures (wholetruth-d-full)',
   4: 'white, ink, berry accents; fine (wholetruth-d-full)',
   6: '"We\'re re-building the world\'s trust in food." "Real food is flawed." (wholetruth-d-full)',
   7: 'ingredient-first packs, founder and team, press strip (wholetruth-d-full)',
   8: 'bar pack small in the hero (wholetruth-m-top)',
   9: 'hero CTA goes to a story, not a product; no price (wholetruth-m-top)',
   10: 'annotated system recognisable with logo hidden (wholetruth-d-full)'}),
 'sleepyowl': ([4, 3, 3, 3, None, 3, 3, 4, 3, 3], {
   1: '73% desktop: pack plus glass, ice, cold brew in context; good light (sleepyowl-d-top, sleepyowl-d-full)',
   2: 'condensed display caps; competent (sleepyowl-d-top)',
   3: 'hero, tile grid, product row, merch grid (sleepyowl-d-full)',
   4: 'per-product colour, no page system (sleepyowl-d-full)',
   6: 'numbers in the hero ("15g whey, 2 espresso shots") (sleepyowl-d-top)',
   7: 'press strip and reviews (sleepyowl-d-full)',
   8: 'pack and glass large on desktop; mobile hero is a carousel slide with a smaller pack (sleepyowl-d-top, sleepyowl-m-top); lowered from 5 after blind scorer',
   9: 'CTA, no price (sleepyowl-d-top)',
   10: 'polished commerce; ice-splash cliché (sleepyowl-d-top)'}),
}

def d5(m):  # motion restraint from the probe (rule written before scoring)
    n, r = m['no-preference'], m['reduce']; s = 4
    if n['carousel_nodes'] > 20: s -= 1                       # carousel-driven page
    if r['running_anim_max'] > 2 or r['autoplay_videos'] > 0: s -= 1  # ignores reduced motion
    if n['running_anim_max'] > 20: s -= 1                      # constant motion
    return max(1, s)

mot, cov = J('motion.json'), {**J('cov-a.json'), **J('cov-b.json'), **J('cov-ours.json')}
key = J('blind-key.json'); inv = {v: k for k, v in key.items()}
blind = {}
raw = os.path.join(H, 'blind-scores-raw.csv')
if os.path.exists(raw):
    lines = [l for l in open(raw) if l.strip() and (l[0] in 'ABCDEFGHIJ' and l[1] == ',' or l.startswith('site,'))]
    for row in csv.DictReader(lines):
        blind[key[row['site'].strip()]] = row

def covstr(s):
    out = {}
    for vk in 'dm':
        c = cov[s]['views'][vk].get('coverage') or []
        out[vk] = round(st.mean(x['photo_pct'] for x in c), 1) if c else None
    if s == 'humantra': out['d'] = None  # inner scroll container: desktop coverage invalid
    return out

rows, summ = [], []
for s, (brand, url) in SITES.items():
    sc, why = P[s]; sc = sc[:]; sc[4] = d5(mot[s]); c = covstr(s)
    vis = cov[s].get('visited', '2026-12-07')
    rows.append([brand, url, vis, '1366+390', *sc, 'primary', f"photo% d={c['d']} m={c['m']}; " + ' | '.join(f'd{k}: {v}' for k, v in why.items())])
    if s in blind:
        b = blind[s]; bs = [int(b[f'd{i}']) if i != 5 else sc[4] for i in range(1, 11)]
        rows.append([brand, url, vis, '1366+390', *bs, 'blind (fresh instance, letter ' + inv[s] + ')', b.get('notes', '')])

with open(os.path.join(H, '..', 'scores.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['brand', 'url', 'visited', 'viewport', *[f'd{i}' for i in range(1, 11)], 'scorer', 'notes']); w.writerows(rows)

prim = {r[0]: r[4:14] for r in rows if r[14] == 'primary'}
bl = {r[0]: r[4:14] for r in rows if r[14].startswith('blind')}
ours = SITES['ours'][0]; bench = [b for b in prim if b != ours]
summ.append('dim | ours P | ours B | bench median P | bench top P (who) | target')
targets = []
for i, d in enumerate(DIMS):
    vals = [prim[b][i] for b in bench]; med = st.median(vals); top = max(vals)
    who = ','.join(b.split(' ')[0] for b in bench if prim[b][i] == top)
    tgt = max(4, top) if i in (0, 7, 9) else max(4, int(med + 0.99))
    targets.append(tgt)
    summ.append(f"{d} | {prim[ours][i]} | {bl.get(ours, ['-']*10)[i]} | {med} | {top} ({who}) | {tgt}")
tot = lambda v: sum(v)
summ.append('')
summ.append('totals (of 50) primary: ' + ', '.join(f"{b.split(' (')[0]}={tot(prim[b])}" for b in prim))
if bl: summ.append('totals (of 50) blind:   ' + ', '.join(f"{b.split(' (')[0]}={tot(bl[b])}" for b in bl))
summ.append(f"benchmark median total primary: {st.median([tot(prim[b]) for b in bench])}; top: {max(tot(prim[b]) for b in bench)}")
if bl:
    summ.append(f"benchmark median total blind: {st.median([tot(bl[b]) for b in bench if b in bl])}")
    summ.append('disagreements > 1 point (primary vs blind):')
    for b in prim:
        if b in bl:
            for i in range(10):
                if abs(prim[b][i] - bl[b][i]) > 1: summ.append(f"  {b} {DIMS[i]}: P={prim[b][i]} B={bl[b][i]}")
summ.append('photo coverage mean of first 3 viewports (d / m): ' + '; '.join(f"{s}={covstr(s)['d']}/{covstr(s)['m']}" for s in SITES))
open(os.path.join(H, 'summary.txt'), 'w').write('\n'.join(summ) + '\n'); print('\n'.join(summ))
