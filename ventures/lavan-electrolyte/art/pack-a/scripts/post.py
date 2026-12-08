"""Post: burn a visible "Render" caption into each master, export WebP for the page, build the contact sheet.
python -I post.py <renders dir (A*.png)> <pack-a dir> <fonts dir>"""
import os, sys, glob
from PIL import Image, ImageDraw, ImageFont
src, out, fonts = sys.argv[1:4]
NAMES = dict(A1='A1_hero-3q', A2='A2_back-panel', A3='A3_open-box-tracker', A4='A4_flavour-trio', A5='A5_desk-window')
os.makedirs(f'{out}/png', exist_ok=True); os.makedirs(f'{out}/web', exist_ok=True)
CAP = 'Render of the planned pack. Internal concept, dummy label values.'
done = []
for k, nm in NAMES.items():
    p = os.path.join(src, f'{k}.png')
    if not os.path.exists(p): continue
    im = Image.open(p).convert('RGB'); d = ImageDraw.Draw(im)
    fs = round(im.width * 0.0125); f = ImageFont.truetype(os.path.join(fonts, 'InstrumentSans-500.ttf'), fs)
    tw = d.textlength(CAP, font=f); pad = round(fs * 0.6); x, y = pad * 2, im.height - fs - pad * 4
    d.rectangle([x - pad, y - pad, x + tw + pad, y + fs + pad * 1.4], fill=(246, 241, 231))
    d.text((x, y), CAP, font=f, fill=(20, 32, 27))
    im.save(f'{out}/png/{nm}_render.png', optimize=True)
    w = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    q = 82
    while True:
        w.save(f'{out}/web/{nm}_render.webp', quality=q, method=6)
        if os.path.getsize(f'{out}/web/{nm}_render.webp') <= 200_000 or q <= 60: break
        q -= 4
    done.append((nm, im))
    print(nm, im.size, os.path.getsize(f'{out}/png/{nm}_render.png') // 1024, 'KB png;',
          os.path.getsize(f'{out}/web/{nm}_render.webp') // 1024, 'KB webp q', q)
# contact sheet
H = 640; tiles = [(nm, im.resize((round(im.width * H / im.height), H), Image.LANCZOS)) for nm, im in done]
f = ImageFont.truetype(os.path.join(fonts, 'InstrumentSans-500.ttf'), 26)
rows, cur, wmax = [], [], 2200
for t in tiles:
    if sum(x[1].width + 20 for x in cur) + t[1].width > wmax: rows.append(cur); cur = []
    cur.append(t)
rows.append(cur)
S = Image.new('RGB', (wmax + 20, 70 + len(rows) * (H + 60)), (246, 241, 231)); d = ImageDraw.Draw(S)
d.text((20, 20), 'Pack A renders (not photographs). Placeholder name "maximus". 2026-12-08. Internal concept; dummy label values.',
       font=f, fill=(20, 32, 27))
y = 70
for r in rows:
    x = 20
    for nm, t in r:
        S.paste(t, (x, y)); d.text((x, y + H + 10), 'RENDER ' + nm, font=f, fill=(20, 32, 27)); x += t.width + 20
    y += H + 60
S.save(f'{out}/contact-sheet.png', optimize=True); print('contact sheet', S.size)
