# Builds founder-kit/refs/: small JPEG copies of our renders and flat pack art, named by shot.
# Run from anywhere: python3 make_refs.py
import os
from PIL import Image
ART = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
OUT = os.path.join(ART, 'ai-imagery', 'founder-kit', 'refs')
SRC = {
 'render-R1-desk': 'renders/web/R1_hero-desk-3x2_render.webp',
 'render-R1v-desk-portrait': 'renders/web/R1v_hero-desk-4x5_render.webp',
 'render-R2-flatlay': 'renders/web/R2_range-flatlay_render.webp',
 'render-R3-macro': 'renders/web/R3_stick-macro_render.webp',
 'render-R4-desk-wide': 'renders/web/R4_desk-laptop-water_render.webp',
 'render-R9-trio': 'renders/web/R9_flavour-trio_render.webp',
 'flat-carton-variety': 'renders/textures/carton_variety_front.png',
 'flat-carton-nimbu': 'renders/textures/carton_nimbu_front.png',
 'flat-carton-orange': 'renders/textures/carton_orange_front.png',
 'flat-carton-aampanna': 'renders/textures/carton_aampanna_front.png',
 'flat-stick-nimbu': 'renders/textures/stick_nimbu_front.png',
 'flat-stick-orange': 'renders/textures/stick_orange_front.png',
 'flat-stick-aampanna': 'renders/textures/stick_aampanna_front.png',
}
SHOTS = {
 'S01': ['render-R1-desk', 'flat-carton-variety'],
 'S02': ['flat-stick-nimbu', 'render-R3-macro', 'render-R1-desk'],
 'S03': ['flat-stick-nimbu', 'render-R1-desk'],
 'S04': ['render-R2-flatlay', 'render-R9-trio'],
 'S05': ['flat-carton-nimbu', 'flat-carton-orange', 'flat-carton-aampanna', 'render-R2-flatlay'],
 'S06': ['flat-stick-orange', 'render-R4-desk-wide'],
 'S07': ['render-R1-desk', 'flat-carton-variety'],
 'S08': ['flat-carton-variety', 'flat-stick-aampanna', 'render-R1v-desk-portrait'],
 'S09': ['render-R3-macro', 'flat-stick-nimbu'],
 'S10': ['render-R1v-desk-portrait', 'flat-carton-variety'],
 'S11': ['render-R9-trio', 'flat-stick-nimbu', 'flat-stick-orange', 'flat-stick-aampanna'],
 'S12': ['flat-carton-variety', 'render-R1v-desk-portrait'],
}
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    os.remove(os.path.join(OUT, f))
for shot, keys in SHOTS.items():
    for i, k in enumerate(keys, 1):
        im = Image.open(os.path.join(ART, SRC[k])).convert('RGB')
        im.thumbnail((1600, 1600), Image.LANCZOS)
        p = os.path.join(OUT, f'{shot}_ref{i}_{k}.jpg')
        im.save(p, quality=88, optimize=True)
        print(os.path.basename(p), im.size, os.path.getsize(p)//1024, 'KB')
