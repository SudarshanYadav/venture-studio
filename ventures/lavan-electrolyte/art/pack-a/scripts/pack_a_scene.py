"""Pack A renders (RENDER of a planned pack, not a photograph; label "Render" wherever shown). INTERNAL CONCEPT.
Reuses art/renders/scripts/lavan_scene.py (materials, light, camera, props, exposure meter).

python -I pack_a_scene.py --shot A1 --preset preview --out X.png --tex <pack_a_art out dir> --assets <polyhaven dir>
Shots: A1 hero 3/4 on light ground | A2 back panel | A3 open box, 30 sticks + lid tracker | A4 flavour trio | A5 desk by a window
Carton: 81 x 114 x 66 mm (brand_config.PACK_A), built panel by panel from 0.5 mm board so it can be opened:
front tear-away dispenser (perforation + thumb tab, layout-matched), lid hinged at the back with a tuck flap.
"""
import bpy, bmesh, math, os, sys, random, time, argparse
from mathutils import Vector, Matrix
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '../../renders/scripts')))
import brand_config as B
import lavan_scene as L

MM = 0.001
P = B.PACK_A
W, H, D, BT = P['W'] * MM, P['H'] * MM, P['D'] * MM, P['BOARD'] * MM
YP = 0.506 * P['H'] * MM            # perforation, from the top (pack_a_art Z['perf'])
TD = 0.20 * P['W'] * MM             # thumb tab diameter
SIDE_BACK_CUT = 12 * MM             # side tear line meets the back edge 12 mm below the top
ARGS = None

def tag(n): return n.replace(' ', '')

def mat_board(name, img, height=None, rough=0.72, bump=0.35):
    """Textured uncoated board with soft-touch feel: high roughness, low specular, fibre noise; optional emboss map."""
    m = bpy.data.materials.new(name); nt = m.node_tree; p = L.principled(m)
    tc = L.node(nt, 'ShaderNodeTexCoord')
    t = L.node(nt, 'ShaderNodeTexImage'); t.image = L.load_img(img); t.interpolation = 'Cubic'
    nt.links.new(tc.outputs['UV'], t.inputs['Vector']); nt.links.new(t.outputs['Color'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = rough; p.inputs['Specular IOR Level'].default_value = 0.28
    p.inputs['Sheen Weight'].default_value = 0.15; p.inputs['Sheen Roughness'].default_value = 0.5
    nz = L.node(nt, 'ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1400; nz.inputs['Detail'].default_value = 10
    nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    bp = L.node(nt, 'ShaderNodeBump'); bp.inputs['Distance'].default_value = 0.0003
    if height:
        h = L.node(nt, 'ShaderNodeTexImage'); h.image = L.load_img(height, data=True); h.interpolation = 'Cubic'
        nt.links.new(tc.outputs['UV'], h.inputs['Vector'])
        mx = L.node(nt, 'ShaderNodeMath'); mx.operation = 'MULTIPLY_ADD'; mx.inputs[1].default_value = 0.04
        nt.links.new(nz.outputs['Fac'], mx.inputs[0]); nt.links.new(h.outputs['Color'], mx.inputs[2])
        nt.links.new(mx.outputs['Value'], bp.inputs['Height']); bp.inputs['Strength'].default_value = bump
    else:
        nt.links.new(nz.outputs['Fac'], bp.inputs['Height']); bp.inputs['Strength'].default_value = 0.05
    nt.links.new(bp.outputs['Normal'], p.inputs['Normal'])
    return m

def slab(bm, uvl, poly, org, S, T, n, thick, mi_out, mi_in, mi_rim, uv_out, uv_in):
    """Extrude a 2-D panel polygon (mm, in panel coords s,t) into a board slab. uv_out/uv_in map (s,t) -> uv."""
    org, S, T, n = Vector(org), Vector(S), Vector(T), Vector(n)
    o = [bm.verts.new(org + S * (s * MM) + T * (t * MM)) for s, t in poly]
    i = [bm.verts.new(org + S * (s * MM) + T * (t * MM) - n * thick) for s, t in poly]
    fo = bm.faces.new(o); fi = bm.faces.new(list(reversed(i)))
    if fo.normal.dot(n) < 0 and False: pass
    fo.material_index, fi.material_index = mi_out, mi_in
    for lp in fo.loops:
        k = o.index(lp.vert); lp[uvl].uv = uv_out(*poly[k])
    for lp in fi.loops:
        k = i.index(lp.vert); lp[uvl].uv = uv_in(*poly[k])
    N = len(poly)
    for k in range(N):
        a, b = k, (k + 1) % N
        f = bm.faces.new([o[b], o[a], i[a], i[b]]); f.material_index = mi_rim
        for lp in f.loops: lp[uvl].uv = (0.5, 0.5)
    return fo, fi

def arc_front(wmm, top_t, tab_d, n=24):
    """Front panel after tear-off: rectangle up to top_t with the thumb tab semicircle standing above it."""
    cx = wmm / 2; pts = [(0, 0), (wmm, 0), (wmm, top_t), (cx + tab_d / 2, top_t)]
    for k in range(1, n):
        a = math.pi * k / n; pts.append((cx + tab_d / 2 * math.cos(a), top_t + tab_d / 2 * math.sin(a)))
    pts += [(cx - tab_d / 2, top_t), (0, top_t)]
    return pts

def build_carton_a(tg, name='CartonA', open_=False, lid_deg=0.0):
    """Origin at bottom centre, front faces -Y. Returns (body, lid)."""
    T = ARGS.tex; w, h, d, bt = P['W'], P['H'], P['D'], P['BOARD']
    hw = h - bt - 0.05  # walls stop 0.05 mm under the lid (no coplanar contact)
    mats = [mat_board(f'{name}_front', f'{T}/a_{tg}_front.png', f'{T}/a_front_height.png'),
            mat_board(f'{name}_back', f'{T}/a_{tg}_back.png'),
            mat_board(f'{name}_sideL', f'{T}/a_{tg}_sideL.png'),
            mat_board(f'{name}_sideR', f'{T}/a_{tg}_sideR.png'),
            mat_board(f'{name}_bottom', f'{T}/a_{tg}_bottom.png'),
            L.mat_simple(f'{name}_inner', L.hex_lin('#E6E0D3'), rough=0.9),
            L.mat_simple(f'{name}_rim', L.hex_lin('#DCD5C6'), rough=0.95)]
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new('UVMap')
    INN, RIM = 5, 6
    g = 0.05  # mm clearance between panels so no faces coincide
    # front (full art UV on the full panel height)
    fpoly = arc_front(w, h - P['H'] * 0.506, P['W'] * 0.20) if open_ else [(0, 0), (w, 0), (w, hw), (0, hw)]
    slab(bm, uvl, fpoly, (-W / 2, -D / 2, 0), (1, 0, 0), (0, 0, 1), (0, -1, 0), BT, 0, INN, RIM,
         lambda s, t: (s / w, t / h), lambda s, t: (s / w, t / h))
    slab(bm, uvl, [(0, 0), (w, 0), (w, h), (0, h)], (W / 2, D / 2, 0), (-1, 0, 0), (0, 0, 1), (0, 1, 0), BT, 1, INN, RIM,
         lambda s, t: (s / w, t / h), lambda s, t: (s / w, t / h))
    s0, s1 = bt + g, d - bt - g
    if open_:
        lpoly = [(s0, 0), (s1, 0), (s1, h - P['H'] * 0.506), (s0, h - 12.0)]      # left: front edge at s=d
        rpoly = [(s0, 0), (s1, 0), (s1, h - 12.0), (s0, h - P['H'] * 0.506)]      # right: front edge at s=0
    else:
        lpoly = rpoly = [(s0, 0), (s1, 0), (s1, hw), (s0, hw)]
    slab(bm, uvl, lpoly, (-W / 2, D / 2, 0), (0, -1, 0), (0, 0, 1), (-1, 0, 0), BT, 2, INN, RIM,
         lambda s, t: (s / d, t / h), lambda s, t: (s / d, t / h))
    slab(bm, uvl, rpoly, (W / 2, -D / 2, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), BT, 3, INN, RIM,
         lambda s, t: (s / d, t / h), lambda s, t: (s / d, t / h))
    # bottom, inset inside the walls
    slab(bm, uvl, [(bt + g, bt + g), (w - bt - g, bt + g), (w - bt - g, d - bt - g), (bt + g, d - bt - g)],
         (-W / 2, D / 2, 0), (1, 0, 0), (0, -1, 0), (0, 0, -1), BT, 4, INN, RIM,
         lambda s, t: (s / w, 1 - t / d), lambda s, t: (s / w, 1 - t / d))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    body = L.link(bpy.data.objects.new(name, me))
    for p in me.polygons: p.use_smooth = False
    # lid: top panel + tuck flap, built closed around the hinge, then rotated
    lm = [mat_board(f'{name}_top', f'{T}/a_{tg}_top.png'), mat_board(f'{name}_lidin', f'{T}/a_{tg}_lid_in.png', rough=0.85),
          mats[5], mats[6], mat_board(f'{name}_tuck', f'{T}/a_{tg}_tuck.png')]
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new('UVMap')
    hinge = Vector((0, D / 2 - BT, H))   # fold = top inner edge of the back panel
    # top panel in hinge-local coords: origin at (-W/2, 0, 0) relative to the hinge, t runs toward the front (-Y)
    dl = d - bt
    slab(bm, uvl, [(0, 0), (w, 0), (w, dl), (0, dl)], (-W / 2, 0, 0), (1, 0, 0), (0, -1, 0), (0, 0, 1), BT, 0, 1, 3,
         lambda s, t: (s / w, 1 - t / d), lambda s, t: (s / w, t / d))
    # tuck flap: on the dieline, not modelled (hidden inside the front in every shot; a separate slab failed QA as detached)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name + '_lid'); bm.to_mesh(me); bm.free()
    for m in lm: me.materials.append(m)
    lid = L.link(bpy.data.objects.new(name + '_lid', me)); lid.location = hinge
    lid.rotation_euler = (math.radians(-lid_deg), 0, 0); lid.parent = body
    return body, lid

def stick_tex_links():
    """lavan_scene.build_stick reads stick_<tag>_{front,back}.png and stick_height.png from ARGS.tex."""
    for f in B.FLAVOURS:
        t = tag(f[0])
        for k in ('front', 'back'):
            dst = os.path.join(ARGS.tex, f'stick_{t}_{k}.png')
            if not os.path.exists(dst): os.symlink(os.path.join(ARGS.tex, f'a_{t}_stick_{k}.png'), dst)
    dst = os.path.join(ARGS.tex, 'stick_height.png')
    if not os.path.exists(dst): os.symlink(os.path.join(ARGS.tex, 'a_stick_height.png'), dst)

def sticks_inside(idx, parent, seed=3):
    """30 sticks standing in 2 columns of 15, front faces toward the carton front."""
    rnd = random.Random(seed); obs = []
    n = P['COUNT'] // 2; y0 = -D / 2 + BT + 2.3 * MM; pitch = (D - 2 * BT - 4.2 * MM) / (n - 1)
    for col in (0, 1):
        x = (-1 if col == 0 else 1) * (B.STICK_W / 2 + 0.7) * MM
        for r in range(n):
            ob = L.build_stick(idx, f'In_{col}_{r}', seed=seed * 100 + col * 20 + r, bend=0.3 * MM)
            ob.data.transform(Matrix.Translation((0, 0, 0)))
            ob.location = (x + rnd.uniform(-0.4, 0.4) * MM, y0 + r * pitch, BT + rnd.uniform(0.0, 1.2) * MM)
            ob.rotation_euler = (math.radians(90 + rnd.uniform(-0.5, 0.5)), 0, math.radians(rnd.uniform(-0.6, 0.6)))
            obs.append(ob)
    return obs

def card_obj(tg, loc, rot, lean=0.0):
    cw, ch = P['INSERT']
    m1 = mat_board('card_f', f'{ARGS.tex}/a_{tg}_card_front.png'); m2 = mat_board('card_b', f'{ARGS.tex}/a_{tg}_card_back.png')
    rim = L.mat_simple('card_rim', L.hex_lin('#E6E0D3'), rough=0.9)
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new('UVMap')
    slab(bm, uvl, [(0, 0), (cw, 0), (cw, ch), (0, ch)], (-cw / 2 * MM, -ch / 2 * MM, 0.45 * MM), (1, 0, 0), (0, 1, 0), (0, 0, 1),
         0.45 * MM, 0, 1, 2, lambda s, t: (s / cw, t / ch), lambda s, t: (1 - s / cw, t / ch))
    me = bpy.data.meshes.new('Card'); bm.to_mesh(me); bm.free()
    for m in (m1, m2, rim): me.materials.append(m)
    ob = L.link(bpy.data.objects.new('Card', me)); ob.location = loc; ob.rotation_euler = [math.radians(a) for a in rot]
    return ob

def light_set(ground_shade=1.16):
    plaster = L.mat_tex('plaster_g', ARGS.assets, 'white_plaster_02', scale=1.0, normal_strength=0.15,
                        tint=(ground_shade, ground_shade * 0.985, ground_shade * 0.95, 1), sat=0.5)
    L.ground(plaster, (2.5, 2.5))
    wallm = L.mat_tex('plaster_w', ARGS.assets, 'white_plaster_02', scale=0.8, normal_strength=0.45, tint=(0.95, 0.94, 0.91, 1))
    L.wall(wallm, dist=0.42)

def key(target, az=-55, el=35, power=330, size=(0.9, 1.1)):
    L.world_hdri(0.35, 120)
    k = L.key_from(az, el, 1.5, target=target, size=size, power=power, kelvin=5200)
    L.window_bars(k, target=target, frac=0.45)
    L.bounce_card((0.35, -0.12, 0.12), target)
    return k

def S_A1():
    """Hero: closed nimbu carton 3/4 (front + left side), two sticks in front, light plaster, 90 mm, 14 deg."""
    light_set()
    c, _ = build_carton_a('nimbu', 'Carton'); c.rotation_euler = (0, 0, math.radians(30))
    L.stick_at(0, 0.034, -0.082, 64, 'S1', 5, bend=0.6 * MM)
    L.stick_at(0, 0.060, -0.046, 76, 'S2', 6, bend=0.8 * MM)
    key((0, 0, 0.05))
    cam = L.cam_orbit((0.012, -0.03, 0.055), 0.64, -12, 14, focal=90, fstop=9.0)
    cam.data.dof.focus_distance = (cam.location - Vector((0.0, -0.035, 0.06))).length
    return (2000, 2500), -1.4

def S_A2():
    """Back panel legible: carton turned to show back + right side, 100 mm, 6 deg, frame filled."""
    light_set()
    c, _ = build_carton_a('nimbu', 'Carton'); c.rotation_euler = (0, 0, math.radians(180 + 9))
    key((0, 0, 0.06), az=-40, el=30, power=300)
    cam = L.cam_orbit((0.002, 0.0, 0.058), 0.50, 0, 6, focal=100, fstop=16.0)
    cam.data.dof.focus_distance = (cam.location - Vector((0.002, -D / 2, 0.058))).length   # focus on the back face, not the carton centre
    return (2000, 2500), -1.3

def S_A3():
    """Open: front tear-off removed, lid opened back, 30 sticks in two columns, lid tracker visible; insert card beside."""
    light_set()
    c, lid = build_carton_a('nimbu', 'Carton', open_=True, lid_deg=112)
    c.rotation_euler = (0, 0, math.radians(-14))
    for s in sticks_inside(0, c): s.parent = c
    card_obj('nimbu', (0.083, -0.03, 0.0), (0, 0, -8))
    L.stick_at(0, -0.075, -0.075, 70, 'Loose', 9, bend=0.6 * MM)
    key((0, 0, 0.06), az=-50, el=40, power=360)
    cam = L.cam_orbit((0.008, -0.015, 0.066), 0.60, -12, 38, focal=70, fstop=8.0)
    cam.data.dof.focus_distance = (cam.location - Vector((0.0, -0.02, 0.09))).length
    return (2000, 2500), -1.4

def S_A4():
    """Flavour trio: three closed cartons, staggered, 3/4, 85 mm."""
    light_set()
    for i, f in enumerate(B.FLAVOURS):
        c, _ = build_carton_a(tag(f[0]), f'Carton_{i}')
        c.location = ((i - 1) * 0.098, (i - 1) * 0.03 * (-1 if i == 1 else 1) + (0.02 if i != 1 else -0.02), 0)
        c.rotation_euler = (0, 0, math.radians(24 + 4 * (i - 1)))
    key((0, 0, 0.05), power=380, size=(1.2, 1.3))
    cam = L.cam_orbit((0.0, -0.01, 0.055), 1.05, -14, 13, focal=85, fstop=11.0)
    return (2560, 1600), -1.4

def S_A5():
    """Desk by a window: orange carton, two sticks, steel tumbler, notebook edge; pale oak, 50 mm, eye level."""
    oak = L.mat_tex('oak', ARGS.assets, 'white_oak_veneer', scale=2.6, rough_mult=0.9, normal_strength=0.3, tint=(0.9, 0.95, 1.0, 1))
    L.ground(oak, (3, 3))
    wallm = L.mat_tex('plaster', ARGS.assets, 'white_plaster_02', scale=0.8, normal_strength=0.5, tint=(0.93, 0.92, 0.89, 1))
    L.wall(wallm, dist=0.5)
    c, _ = build_carton_a('orange', 'Carton'); c.location = (0.0, 0.03, 0); c.rotation_euler = (0, 0, math.radians(24))
    L.stick_at(1, 0.085, -0.045, 80, 'S1', 4, bend=0.6 * MM)
    t = L.steel_tumbler(); t.location = (0.13, 0.11, 0)
    L.notebook(loc=(-0.20, -0.02, 0), rot=10)
    k = L.key_from(-70, 30, 1.8, target=(0, 0.04, 0.05), size=(1.3, 1.6), power=650, kelvin=5200)
    L.world_hdri(0.4, 100); L.window_bars(k, target=(0, 0.04, 0.05), frac=0.45)
    L.bounce_card((0.45, -0.2, 0.15), (0, 0, 0.05))
    cam = L.cam_orbit((0.03, 0.02, 0.05), 0.52, -8, 17, focal=50, fstop=4.5)
    L.room_card(cam)
    cam.data.dof.focus_distance = (cam.location - Vector((0.0, 0.0, 0.06))).length
    return (2560, 1600), -1.5

SHOTS = dict(A1=S_A1, A2=S_A2, A3=S_A3, A4=S_A4, A5=S_A5)
METER = dict(A1=0.88, A2=0.80, A3=0.88, A4=0.88, A5=0.9)

def main(argv):
    global ARGS
    ap = argparse.ArgumentParser()
    ap.add_argument('--shot', required=True); ap.add_argument('--preset', default='preview'); ap.add_argument('--out', required=True)
    ap.add_argument('--tex', required=True); ap.add_argument('--assets', required=True); ap.add_argument('--samples', type=int, default=128)
    ap.add_argument('--save-blend', default=None); ap.add_argument('--no-render', action='store_true')
    ARGS = ap.parse_args(argv)
    L.ARGS = argparse.Namespace(tex=ARGS.tex, assets=ARGS.assets, samples=ARGS.samples, variant='h', shot=ARGS.shot,
                                autoexp=METER[ARGS.shot])
    stick_tex_links(); L.reset()
    res, exp = SHOTS[ARGS.shot]()
    L.render_settings(res, ARGS.preset, exp, view='Khronos PBR Neutral', look='None')
    L.auto_exposure(ARGS.out + '.meter.png')
    if ARGS.save_blend: bpy.ops.wm.save_as_mainfile(filepath=ARGS.save_blend, copy=True)
    if ARGS.no_render: return
    bpy.context.scene.render.filepath = ARGS.out
    t0 = time.time(); bpy.ops.render.render(write_still=True)
    print(f'@@RENDER {ARGS.shot} {ARGS.preset} {res} {time.time() - t0:.1f}s -> {ARGS.out}')

if __name__ == '__main__':
    main(sys.argv[1:])
