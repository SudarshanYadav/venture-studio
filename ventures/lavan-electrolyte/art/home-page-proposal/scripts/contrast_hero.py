import json, os
from PIL import Image
D = '/tmp/claude-0/s/311494499934/scratchpad/contrast'
def lum(rgb):
    c = [x / 255 for x in rgb]; c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
INK = lum((0x14, 0x20, 0x1B))
boxes = json.load(open(os.path.join(D, 'boxes.json'))); out = {}
for k, bs in boxes.items():
    im = Image.open(os.path.join(D, k + '.png')).convert('RGB')
    for b in bs:
        x0, y0 = max(0, int(b['x'])), max(0, int(b['y'])); x1, y1 = min(im.width, int(b['x'] + b['w'])), min(im.height, int(b['y'] + b['h']))
        if x1 <= x0 or y1 <= y0: continue
        L = sorted(lum(p) for p in im.crop((x0, y0, x1, y1)).getdata())
        dark = L[int(len(L) * 0.05)]; med = L[len(L) // 2]
        out.setdefault(k, []).append((b['sel'][:28], round((dark + 0.05) / (INK + 0.05), 2), round((med + 0.05) / (INK + 0.05), 2)))
for k, v in out.items():
    print(k); [print('  ', s, 'worst-5%', w, 'median', m, 'PASS' if w >= 4.5 else ('PASS-large' if w >= 3 else 'FAIL')) for s, w, m in v]
json.dump(out, open('/home/user/venture-studio/ventures/lavan-electrolyte/art/home-page-proposal/comps/contrast.json', 'w'), indent=1)
