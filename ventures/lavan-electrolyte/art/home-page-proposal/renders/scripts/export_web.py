"""PNG master -> WebP for the page. Hero exports must be <= 200 KB (quality bar W14). Usage: python export_web.py <png_dir> <web_dir>"""
import sys, os
from PIL import Image
SRC, DST = sys.argv[1], sys.argv[2]
SPEC = {  # master name -> (web name, long side px)
    'H1_hero-open-box-16x9_render.png': ('H1_hero-open-box-16x9_render.webp', 2400),
    'H1m_hero-open-box-4x5_render.png': ('H1m_hero-open-box-4x5_render.webp', 1500),
    'H2_flavour-sticks-flatlay-1x1_render.png': ('H2_flavour-sticks-flatlay-1x1_render.webp', 1600),
}
for src, (dst, side) in SPEC.items():
    p = os.path.join(SRC, src)
    if not os.path.exists(p): print('missing', src); continue
    im = Image.open(p).convert('RGB'); s = side / max(im.size)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    for q in (82, 78, 74, 70, 66, 62, 58):
        out = os.path.join(DST, dst); im.save(out, 'WEBP', quality=q, method=6)
        if os.path.getsize(out) <= 200_000: break
    print(dst, im.size, 'q', q, os.path.getsize(out) // 1000, 'KB')
