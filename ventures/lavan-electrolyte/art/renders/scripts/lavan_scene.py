"""Parametric render scenes for the Lavan planned pack (round 6: light paper carton, level ring + wordmark).
Every render is a RENDER of a planned pack, not a photograph. Label it "Render" wherever it is shown.

Run (bpy 5.3 wheel, CPU):
  python -I lavan_scene.py --shot R1 --preset preview --out /path/R1.png --tex <textures dir> --assets <polyhaven dir>
Shots: R1 hero, R2 range flat-lay, R3 stick macro, R4 desk, R5 still life, R7 glass (colour provisional),
       R8 catalogue cut-out, R9 flavour trio.  --save-blend path.blend optional.
Swap the brand art: edit brand_config.py, re-run make_textures.py, re-render. Geometry reads sizes from brand_config.
Units: metres. Pack sizes are provisional (see ../pack-assumptions.md).
"""
import bpy, bmesh, math, os, sys, random, time, argparse
from mathutils import Vector, Matrix, Euler, noise

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import brand_config as B

MM = 0.001
ARGS = None

# ---------------------------------------------------------------- utilities
def srgb_to_lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def hex_lin(h):
    h = h.lstrip('#'); return tuple(srgb_to_lin(int(h[i:i+2], 16) / 255) for i in (0, 2, 4)) + (1.0,)

WB_KELVIN = 5450  # camera white balance: a 5200 K key reads very slightly warm, as a photographer would set it

def kelvin_rgb(k, wb=None):
    """Blackbody colour relative to the camera white balance (WB_KELVIN), linear, normalised to max 1."""
    a = _kelvin_raw(k); b = _kelvin_raw(wb or WB_KELVIN)
    c = [x / y for x, y in zip(a, b)]; m = max(c)
    return tuple(v / m for v in c)

def _kelvin_raw(k):
    """Approximate blackbody colour (Tanner Helland), linear, normalised to max 1."""
    t = k / 100.0
    r = 255 if t <= 66 else 329.698727446 * ((t - 60) ** -0.1332047592)
    g = 99.4708025861 * math.log(t) - 161.1195681661 if t <= 66 else 288.1221695283 * ((t - 60) ** -0.0755148492)
    b = 255 if t >= 66 else (0 if t <= 19 else 138.5177312231 * math.log(t - 10) - 305.0447927307)
    rgb = [max(0, min(255, v)) / 255 for v in (r, g, b)]
    lin = [srgb_to_lin(v) for v in rgb]; m = max(lin)
    return tuple(v / m for v in lin)

def reset():
    for c in (bpy.data.objects, bpy.data.meshes, bpy.data.materials, bpy.data.images, bpy.data.lights,
              bpy.data.cameras, bpy.data.worlds, bpy.data.textures, bpy.data.curves):
        for x in list(c):
            c.remove(x)

def link(ob):
    bpy.context.scene.collection.objects.link(ob); return ob

def node(nt, t, loc=(0, 0)):
    n = nt.nodes.new(t); n.location = loc; return n

def principled(mat):
    return next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')

def load_img(path, data=False):
    im = bpy.data.images.load(path, check_existing=True)
    if data: im.colorspace_settings.is_data = True
    return im

# ---------------------------------------------------------------- materials
def mat_print(name, img_path, rough=0.55, bump_strength=0.04, kind='board', height_img=None, height_offset=0.0):
    """Printed carton board (kind='board') or matte soft-touch laminate (kind='laminate')."""
    m = bpy.data.materials.new(name); nt = m.node_tree; p = principled(m)
    tc = node(nt, 'ShaderNodeTexCoord', (-1200, 0))
    tex = node(nt, 'ShaderNodeTexImage', (-700, 200)); tex.image = load_img(img_path); tex.interpolation = 'Cubic'
    nt.links.new(tc.outputs['UV'], tex.inputs['Vector'])
    # slight print variation and paper fibre via noise into colour and bump
    nz = node(nt, 'ShaderNodeTexNoise', (-900, -300)); nz.inputs['Scale'].default_value = 900 if kind == 'board' else 260
    nz.inputs['Detail'].default_value = 8
    nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    p.inputs['Roughness'].default_value = rough
    p.inputs['Specular IOR Level'].default_value = 0.3 if kind == 'board' else 0.22
    nt.links.new(tex.outputs['Color'], p.inputs['Base Color'])
    bump = node(nt, 'ShaderNodeBump', (-300, -300)); bump.inputs['Strength'].default_value = bump_strength
    bump.inputs['Distance'].default_value = 0.0002
    if height_img:
        # crimp/fin height map: atlas halves (front = left, back = right)
        mp = node(nt, 'ShaderNodeMapping', (-900, -600))
        mp.inputs['Scale'].default_value = (0.5, 1, 1); mp.inputs['Location'].default_value = (height_offset, 0, 0)
        nt.links.new(tc.outputs['UV'], mp.inputs['Vector'])
        h = node(nt, 'ShaderNodeTexImage', (-650, -600)); h.image = load_img(height_img, data=True)
        nt.links.new(mp.outputs['Vector'], h.inputs['Vector'])
        add = node(nt, 'ShaderNodeMath', (-450, -450)); add.operation = 'MULTIPLY_ADD'
        add.inputs[1].default_value = 0.08
        nt.links.new(nz.outputs['Fac'], add.inputs[0]); nt.links.new(h.outputs['Color'], add.inputs[2])
        nt.links.new(add.outputs['Value'], bump.inputs['Height'])
        bump.inputs['Strength'].default_value = 0.35
    else:
        nt.links.new(nz.outputs['Fac'], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], p.inputs['Normal'])
    if kind == 'laminate':
        p.inputs['Sheen Weight'].default_value = 0.0; p.inputs['Sheen Roughness'].default_value = 0.6
    return m

def mat_tex(name, folder, base, scale=1.0, rough_mult=1.0, normal_strength=1.0, tint=None, sat=1.0):
    """Poly Haven CC0 texture set (diff, rough, nor_gl), box/UV mapped by object coords * scale."""
    m = bpy.data.materials.new(name); nt = m.node_tree; p = principled(m)
    tc = node(nt, 'ShaderNodeTexCoord', (-1200, 0)); mp = node(nt, 'ShaderNodeMapping', (-1000, 0))
    mp.inputs['Scale'].default_value = (scale, scale, scale)
    nt.links.new(tc.outputs['UV'], mp.inputs['Vector'])
    d = node(nt, 'ShaderNodeTexImage', (-700, 300)); d.image = load_img(os.path.join(folder, f'{base}_diff_2k.jpg'))
    r = node(nt, 'ShaderNodeTexImage', (-700, 0)); r.image = load_img(os.path.join(folder, f'{base}_rough_2k.jpg'), True)
    n = node(nt, 'ShaderNodeTexImage', (-700, -300)); n.image = load_img(os.path.join(folder, f'{base}_nor_gl_2k.jpg'), True)
    for t in (d, r, n): nt.links.new(mp.outputs['Vector'], t.inputs['Vector'])
    col = d.outputs['Color']
    if sat != 1.0:
        hs = node(nt, 'ShaderNodeHueSaturation', (-500, 300)); hs.inputs['Saturation'].default_value = sat
        nt.links.new(col, hs.inputs['Color']); col = hs.outputs['Color']
    if tint:
        mix = node(nt, 'ShaderNodeMix', (-350, 300)); mix.data_type = 'RGBA'; mix.blend_type = 'MULTIPLY'
        mix.inputs['Factor'].default_value = 1.0
        nt.links.new(col, mix.inputs[6]); mix.inputs[7].default_value = tint
        nt.links.new(mix.outputs[2], p.inputs['Base Color'])
    else:
        nt.links.new(col, p.inputs['Base Color'])
    rm = node(nt, 'ShaderNodeMath', (-400, 0)); rm.operation = 'MULTIPLY'; rm.inputs[1].default_value = rough_mult
    nt.links.new(r.outputs['Color'], rm.inputs[0]); nt.links.new(rm.outputs['Value'], p.inputs['Roughness'])
    nm = node(nt, 'ShaderNodeNormalMap', (-350, -300)); nm.inputs['Strength'].default_value = normal_strength
    nt.links.new(n.outputs['Color'], nm.inputs['Color']); nt.links.new(nm.outputs['Normal'], p.inputs['Normal'])
    return m

def mat_simple(name, color, rough=0.5, metal=0.0, aniso=0.0, transmission=0.0, ior=1.5, coat=0.0):
    m = bpy.data.materials.new(name); p = principled(m)
    p.inputs['Base Color'].default_value = color if len(color) == 4 else tuple(color) + (1,)
    p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metal
    p.inputs['Anisotropic'].default_value = aniso
    p.inputs['Transmission Weight'].default_value = transmission; p.inputs['IOR'].default_value = ior
    p.inputs['Coat Weight'].default_value = coat
    return m

def mat_water(name, tint=None, density=0.0):
    m = mat_simple(name, (1, 1, 1, 1), rough=0.0, transmission=1.0, ior=1.333)
    if tint and density > 0:
        nt = m.node_tree; out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
        va = node(nt, 'ShaderNodeVolumeAbsorption', (0, -300))
        va.inputs['Color'].default_value = tint; va.inputs['Density'].default_value = density
        nt.links.new(va.outputs['Volume'], out.inputs['Volume'])
    return m

# ---------------------------------------------------------------- pack geometry
def build_carton(tag, name='Carton'):
    """Tuck-end carton, front faces -Y, origin at bottom centre. Six UV'd faces + 0.6 mm bevel."""
    w, d, h = B.CARTON_W * MM / 2, B.CARTON_D * MM / 2, B.CARTON_H * MM
    T = ARGS.tex
    mats = [mat_print(f'{name}_front', f'{T}/carton_{tag}_front.png'),
            mat_print(f'{name}_back', f'{T}/carton_{tag}_back.png'),
            mat_print(f'{name}_side', f'{T}/carton_{tag}_side.png'),
            mat_print(f'{name}_top', f'{T}/carton_{tag}_top.png')]
    bm = bmesh.new(); uv = bm.loops.layers.uv.new('UVMap')
    V = {}
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (0, 1):
                V[(sx, sy, sz)] = bm.verts.new((sx * w, sy * d, sz * h))
    full = [(0, 0), (1, 0), (1, 1), (0, 1)]
    faces = [  # (vertex keys CCW from outside, material, uvs)
        ([(-1, -1, 0), (1, -1, 0), (1, -1, 1), (-1, -1, 1)], 0, full),
        ([(1, 1, 0), (-1, 1, 0), (-1, 1, 1), (1, 1, 1)], 1, full),
        ([(1, -1, 0), (1, 1, 0), (1, 1, 1), (1, -1, 1)], 2, full),
        ([(-1, 1, 0), (-1, -1, 0), (-1, -1, 1), (-1, 1, 1)], 2, full),
        ([(-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)], 3, full),
        ([(-1, 1, 0), (1, 1, 0), (1, -1, 0), (-1, -1, 0)], 1, [(0.1, 0.1), (0.9, 0.1), (0.9, 0.4), (0.1, 0.4)]),
    ]
    for keys, mi, uvs in faces:
        f = bm.faces.new([V[k] for k in keys]); f.material_index = mi
        for loop, u in zip(f.loops, uvs): loop[uv].uv = u
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    ob = link(bpy.data.objects.new(name, me))
    bv = ob.modifiers.new('bevel', 'BEVEL'); bv.width = 0.6 * MM; bv.segments = 3; bv.limit_method = 'ANGLE'
    for p in me.polygons: p.use_smooth = True
    me.set_sharp_from_angle(angle=math.radians(30)); bv.harden_normals = True
    return ob

def build_stick(flavour_idx, name='Stick', seed=0, bend=0.0, twist=0.0):
    """Stick sachet lying front-up (+Z), length along +Y from y=0, centred on x.
    Closed mesh: front skin + back skin + 0.24 mm rim; flat crimp seals at both ends; pillowed body."""
    W, L, T, S = B.STICK_W * MM, B.STICK_L * MM, B.STICK_T * MM, B.STICK_SEAL * MM
    e = 0.12 * MM
    NX, NY = 28, 120
    fl = B.FLAVOURS[flavour_idx][0].replace(' ', '')
    m_front = mat_print(f'{name}_front', f'{ARGS.tex}/stick_{fl}_front.png', rough=0.62, kind='laminate',
                        height_img=f'{ARGS.tex}/stick_height.png', height_offset=0.0)
    m_back = mat_print(f'{name}_back', f'{ARGS.tex}/stick_{fl}_back.png', rough=0.62, kind='laminate',
                       height_img=f'{ARGS.tex}/stick_height.png', height_offset=0.5)
    rnd = random.Random(seed)
    off = Vector((rnd.random() * 100, rnd.random() * 100, rnd.random() * 100))
    def smooth(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
    def hgt(u, v):  # u in [0,1] across, v in [0,1] along
        x = 2 * u - 1
        gx = max(0.0, 1 - abs(x) ** 5) ** 0.45
        y = v * L
        ramp = 7 * MM
        gy = smooth((y - S) / ramp) * smooth((L - S - y) / ramp)
        return max(e, T / 2 * gx * gy)
    def warp(x, y, z):
        # gentle irregularity, slight bend along length, slight twist
        n = noise.noise(Vector((x * 40, y * 40, 0)) + off) * 0.25 * MM
        zb = bend * ((y / L - 0.5) ** 2 - 0.25)
        a = twist * (y / L - 0.5)
        xr = x * math.cos(a) - z * math.sin(a); zr = x * math.sin(a) + z * math.cos(a)
        return Vector((xr, y, zr + n + zb))
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new('UVMap')
    front, back = {}, {}
    for j in range(NY + 1):
        for i in range(NX + 1):
            u, v = i / NX, j / NY
            x, y = (u - 0.5) * W, v * L
            h = hgt(u, v)
            front[i, j] = bm.verts.new(warp(x, y, h))
            back[i, j] = bm.verts.new(warp(x, y, -h))
    def face(vs, mi, uvs):
        f = bm.faces.new(vs); f.material_index = mi; f.smooth = True
        for lp, uv in zip(f.loops, uvs): lp[uvl].uv = uv
    for j in range(NY):
        for i in range(NX):
            u0, u1, v0, v1 = i / NX, (i + 1) / NX, j / NY, (j + 1) / NY
            face([front[i, j], front[i + 1, j], front[i + 1, j + 1], front[i, j + 1]], 0,
                 [(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
            face([back[i, j + 1], back[i + 1, j + 1], back[i + 1, j], back[i, j]], 1,
                 [(1 - u0, v1), (1 - u1, v1), (1 - u1, v0), (1 - u0, v0)])
    # rim around the boundary
    ring = [(i, 0) for i in range(NX)] + [(NX, j) for j in range(NY)] + [(i, NY) for i in range(NX, 0, -1)] + [(0, j) for j in range(NY, 0, -1)]
    for k in range(len(ring)):
        a, b = ring[k], ring[(k + 1) % len(ring)]
        face([front[b], front[a], back[a], back[b]], 0, [(0.01, 0.5)] * 4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    me.materials.append(m_front); me.materials.append(m_back)
    ob = link(bpy.data.objects.new(name, me))
    return ob

def place(ob, loc=(0, 0, 0), rot_deg=(0, 0, 0)):
    ob.location = Vector(loc); ob.rotation_euler = Euler([math.radians(a) for a in rot_deg]); return ob

def stick_at(idx, x, y, z_rot, name, seed, bend=0.0, twist=0.0, lift=0.0):
    """Stick lying flat; (x, y) is its centre on the ground; z_rot in degrees."""
    ob = build_stick(idx, name, seed=seed, bend=bend, twist=twist)
    # move origin to stick centre: geometry spans y in [0, L]; z min ~ -T/2
    me = ob.data
    me.transform(Matrix.Translation((0, -B.STICK_L * MM / 2, B.STICK_T * MM / 2 - 0.0)))
    place(ob, (x, y, lift), (0, 0, z_rot))
    return ob

def sticks_row(idxs, x, y, ang, sep=0.037, stagger=0.014, prefix='Stick', seed=0, bend=0.6 * MM, dang=4.0):
    """Lay sticks side by side (no overlap): centre of the first at (x, y), long axis at `ang` deg from +Y."""
    a = math.radians(ang); perp = Vector((math.cos(a), math.sin(a))); along = Vector((-math.sin(a), math.cos(a)))
    obs = []
    for k, i in enumerate(idxs):
        p = Vector((x, y)) + perp * sep * k + along * stagger * k
        obs.append(stick_at(i, p.x, p.y, ang + dang * (k - (len(idxs) - 1) / 2), f'{prefix}_{i}_{k}', seed + k, bend=bend))
    return obs

# ---------------------------------------------------------------- props (generic, unbranded)
def lathe(name, profile, segs=96, mat=None, smooth=True):
    """profile: list of (r, z) going around the solid's cross-section (closed loop), revolved about Z."""
    bm = bmesh.new(); rings = []
    for k in range(segs):
        a = 2 * math.pi * k / segs
        rings.append([bm.verts.new((r * math.cos(a), r * math.sin(a), z)) for r, z in profile])
    n = len(profile)
    for k in range(segs):
        A, Bq = rings[k], rings[(k + 1) % segs]
        for i in range(n - 1):
            f = bm.faces.new([A[i], Bq[i], Bq[i + 1], A[i + 1]]); f.smooth = smooth
    # merge degenerate axis verts (r == 0)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if mat: me.materials.append(mat)
    if smooth: me.set_sharp_from_angle(angle=math.radians(35))  # long smooth quads otherwise bend the shading normals
    return link(bpy.data.objects.new(name, me))

def steel_tumbler(name='Tumbler'):
    """Plain Indian steel tumbler, 70 mm rim, 100 mm tall, 0.8 mm wall, rolled rim."""
    R0, R1, H, t = 31 * MM, 36 * MM, 100 * MM, 0.8 * MM
    prof = [(0, 0), (R0 - 3 * MM, 0), (R0, 1.5 * MM), (R1, H - 2 * MM), (R1 + 0.9 * MM, H - 0.6 * MM), (R1 + 0.4 * MM, H),
            (R1 - t, H - 1.0 * MM), (R0 - t, 1.5 * MM + t), (R0 - 3 * MM, t), (0, t)]
    m = mat_simple('steel', (0.68, 0.66, 0.63, 1), rough=0.16, metal=1.0, aniso=0.35)
    return lathe(name, prof, mat=m)

def drinking_glass(name='Glass', water=None):
    """Plain straight glass 72 mm dia, 110 mm tall, 2 mm wall, 4 mm base. Optional water to 75 mm."""
    R0, R1, H, t, base = 32 * MM, 36 * MM, 110 * MM, 2.0 * MM, 4 * MM
    prof = [(0, 0), (R0 - 1 * MM, 0), (R0, 1 * MM), (R1, H - 0.5 * MM), (R1 - t / 2, H), (R1 - t, H - 0.5 * MM),
            (R0 - t, base + 1 * MM), (R0 - t - 1 * MM, base), (0, base)]
    g = lathe(name, prof, mat=mat_simple('glass', (1, 1, 1, 1), rough=0.0, transmission=1.0, ior=1.5))
    w = None
    if water is not None:
        lvl = 75 * MM
        def rin(z): return (R0 - t) + (R1 - R0) * (z / H) + 0.1 * MM
        wp = [(0, base - 0.1 * MM), (rin(base) - 1 * MM, base - 0.1 * MM), (rin(base + 1.2 * MM), base + 1.2 * MM),
              (rin(lvl - 1 * MM), lvl - 1 * MM), (rin(lvl) - 0.6 * MM, lvl), (0, lvl)]
        w = lathe(name + '_water', wp, mat=water)
    return g, w

def box(name, size, mat, bevel=0.0, loc=(0, 0, 0), mats_by_normal=None):
    sx, sy, sz = [s / 2 for s in size]
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * 2 * sx, v.co.y * 2 * sy, v.co.z * 2 * sz + sz))
    uvl = bm.loops.layers.uv.new('UVMap')
    for f in bm.faces:
        nrm = f.normal
        for lp in f.loops:
            c = lp.vert.co
            lp[uvl].uv = (c.x + c.y, c.z) if abs(nrm.z) < 0.5 else (c.x, c.y)
        if mats_by_normal: f.material_index = 0 if abs(nrm.z) > 0.5 else 1
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if mats_by_normal:
        for m in mats_by_normal: me.materials.append(m)
    else:
        me.materials.append(mat)
    ob = link(bpy.data.objects.new(name, me)); ob.location = loc
    if bevel:
        bv = ob.modifiers.new('bevel', 'BEVEL'); bv.width = bevel; bv.segments = 4
        for p in me.polygons: p.use_smooth = True
        me.set_sharp_from_angle(angle=math.radians(30)); bv.harden_normals = True
    return ob

def notebook(name='Notebook', loc=(0, 0, 0), rot=0):
    """Plain A5 notebook, unbranded: grey-green cloth-board cover, cream page edges."""
    cover = mat_simple('nb_cover', hex_lin('#A89C86'), rough=0.85)
    pages = mat_simple('nb_pages', hex_lin('#EDE6D6'), rough=0.9)
    ob = box(name, (148 * MM, 210 * MM, 9 * MM), None, bevel=1.5 * MM, mats_by_normal=[cover, pages])
    ob.location = loc; ob.rotation_euler = (0, 0, math.radians(rot)); return ob

def pen(name='Pen', loc=(0, 0, 0), rot=0):
    body = mat_simple('pen_body', hex_lin('#1E2622'), rough=0.35, coat=0.3)
    L, r = 140 * MM, 4.5 * MM
    prof = [(0, 0), (0.6 * MM, 0), (r * 0.55, 14 * MM), (r, 22 * MM), (r, L - 3 * MM), (r * 0.8, L), (0, L)]
    ob = lathe(name, prof, segs=48, mat=body)
    ob.rotation_euler = (math.radians(90), 0, math.radians(rot)); ob.location = (loc[0], loc[1], r)
    return ob

def laptop_slab(name='Laptop', loc=(0, 0, 0), rot=0):
    """Closed, unbranded laptop: plain anodised aluminium slab, 304 x 212 x 15 mm."""
    alu = mat_simple('alu', (0.62, 0.62, 0.63, 1), rough=0.32, metal=1.0)
    ob = box(name, (304 * MM, 212 * MM, 15 * MM), alu, bevel=4 * MM)
    ob.location = loc; ob.rotation_euler = (0, 0, math.radians(rot)); return ob

def spoon(name='Spoon', loc=(0, 0, 0), rot=0):
    """Plain steel teaspoon, built as a flattened lathe bowl + handle box (simplified)."""
    steel = mat_simple('spoon_steel', (0.7, 0.68, 0.65, 1), rough=0.12, metal=1.0)
    h = box(name + '_handle', (95 * MM, 8 * MM, 1.6 * MM), steel, bevel=0.7 * MM)
    h.location = (loc[0] + 50 * MM * math.cos(math.radians(rot)), loc[1] + 50 * MM * math.sin(math.radians(rot)), 0.2 * MM)
    h.rotation_euler = (0, math.radians(-2), math.radians(rot))
    bowl = lathe(name + '_bowl', [(0, 0), (8 * MM, 0.8 * MM), (13 * MM, 4 * MM), (12.3 * MM, 4.4 * MM), (7.6 * MM, 1.6 * MM), (0, 0.9 * MM)], segs=48, mat=steel)
    bowl.scale = (1.0, 0.68, 1.0); bowl.location = (loc[0], loc[1], 0)
    bowl.rotation_euler = (0, 0, math.radians(rot))
    return h, bowl

def cloth(name, size, mat, loc=(0, 0, 0), rot=0, folds=4 * MM, seed=3):
    """Linen square with soft folds (subdivided plane + noise displacement)."""
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=160, y_segments=160, size=0.5)
    rnd = random.Random(seed); off = Vector((rnd.random() * 50, rnd.random() * 50, 0))
    uvl = bm.loops.layers.uv.new('UVMap')
    for v in bm.verts:
        x, y = v.co.x * size[0], v.co.y * size[1]
        n = noise.noise(Vector((x * 9, y * 5, 0)) + off) + 0.4 * noise.noise(Vector((x * 22, y * 18, 0)) + off)
        v.co = Vector((x, y, max(0.0, (n + 0.6)) * folds))
    for f in bm.faces:
        f.smooth = True
        for lp in f.loops: lp[uvl].uv = (lp.vert.co.x * 2.5, lp.vert.co.y * 2.5)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(mat)
    ob = link(bpy.data.objects.new(name, me)); ob.location = loc; ob.rotation_euler = (0, 0, math.radians(rot))
    sol = ob.modifiers.new('thick', 'SOLIDIFY'); sol.thickness = 0.6 * MM; sol.offset = 1.0
    return ob

def powder_pile(name='Powder', loc=(0, 0, 0), radius=14 * MM, height=5 * MM, color='#EFEBE2', grains=1800, seed=5):
    """Small heap of off-white powder (neutral colour: no sample colour exists yet)."""
    m = mat_simple('powder', hex_lin(color), rough=0.9)
    p = principled(m); p.inputs['Subsurface Weight'].default_value = 0.15
    p.inputs['Subsurface Radius'].default_value = (0.4 * MM, 0.4 * MM, 0.4 * MM)
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=120, y_segments=120, size=radius * 1.6)
    rnd = random.Random(seed); off = Vector((rnd.random() * 40, rnd.random() * 40, 0))
    for v in bm.verts:
        r = math.hypot(v.co.x, v.co.y * 1.3) / radius
        base = max(0.0, 1 - r) ** 1.6
        n = noise.noise(Vector((v.co.x * 900, v.co.y * 900, 0)) + off) * 0.12 + noise.noise(Vector((v.co.x * 300, v.co.y * 300, 0)) + off) * 0.18
        v.co.z = max(0.0, base * height * (1 + n)) - 0.05 * MM
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    for pg in me.polygons: pg.use_smooth = True
    ob = link(bpy.data.objects.new(name, me)); ob.location = loc
    # loose grains scattered around the heap
    gm = bpy.data.meshes.new(name + '_grains'); gb = bmesh.new()
    for k in range(grains):
        a = rnd.random() * 2 * math.pi; d = radius * (0.85 + rnd.random() ** 3 * 0.9)
        s = (0.06 + rnd.random() * 0.12) * MM
        res = bmesh.ops.create_icosphere(gb, subdivisions=1, radius=s)
        for v in res['verts']:
            v.co += Vector((d * math.cos(a), d * math.sin(a) / 1.3, s * 0.7))
    gb.to_mesh(gm); gb.free(); gm.materials.append(m)
    g = link(bpy.data.objects.new(name + '_grains', gm)); g.location = loc
    return ob, g

# ---------------------------------------------------------------- environment
def ground(mat, size=(2.0, 2.0), loc=(0, 0, 0), name='Ground'):
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5)
    uvl = bm.loops.layers.uv.new('UVMap')
    for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], 0))
    for f in bm.faces:
        for lp in f.loops: lp[uvl].uv = (lp.vert.co.x, lp.vert.co.y)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(mat)
    ob = link(bpy.data.objects.new(name, me)); ob.location = loc; return ob

def wall(mat, dist=0.6, width=3.0, height=2.0, name='Wall'):
    ob = ground(mat, (width, height), name=name)
    ob.rotation_euler = (math.radians(90), 0, 0); ob.location = (0, dist, height / 2 - 0.02)
    return ob

def world_hdri(strength=0.25, rot_deg=0.0):
    w = bpy.data.worlds.new('World'); bpy.context.scene.world = w; nt = w.node_tree
    bg = next(n for n in nt.nodes if n.type == 'BACKGROUND')
    env = node(nt, 'ShaderNodeTexEnvironment', (-500, 0)); env.image = load_img(os.path.join(ARGS.assets, 'blinds_2k.hdr'))
    tc = node(nt, 'ShaderNodeTexCoord', (-900, 0)); mp = node(nt, 'ShaderNodeMapping', (-700, 0))
    mp.inputs['Rotation'].default_value = (0, 0, math.radians(rot_deg))
    nt.links.new(tc.outputs['Generated'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], env.inputs['Vector'])
    hs = node(nt, 'ShaderNodeHueSaturation', (-250, 0)); hs.inputs['Saturation'].default_value = 0.25  # neutralise the HDRI's warm cast
    nt.links.new(env.outputs['Color'], hs.inputs['Color'])
    nt.links.new(hs.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = strength

def area_light(name, loc, target, size=(1.0, 1.0), power=200, kelvin=5200, spread=180):
    ld = bpy.data.lights.new(name, 'AREA'); ld.shape = 'RECTANGLE'; ld.size, ld.size_y = size
    ld.energy = power; ld.color = kelvin_rgb(kelvin); ld.spread = math.radians(spread)
    ob = link(bpy.data.objects.new(name, ld)); ob.location = Vector(loc)
    d = Vector(target) - ob.location; ob.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    ob.visible_camera = False  # softboxes are never in shot (an out-of-focus emitter near the lens veils the frame)
    return ob

def sun(name, az_deg, el_deg, strength=3.0, kelvin=4300, angle_deg=1.0):
    ld = bpy.data.lights.new(name, 'SUN'); ld.energy = strength; ld.color = kelvin_rgb(kelvin); ld.angle = math.radians(angle_deg)
    ob = link(bpy.data.objects.new(name, ld))
    az, el = math.radians(az_deg), math.radians(el_deg)
    d = Vector((-math.cos(el) * math.sin(az), math.cos(el) * math.cos(az), -math.sin(el)))  # direction light travels
    ob.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); return ob

def key_from(az_deg, el_deg, dist, target=(0, 0, 0.05), **kw):
    """Key light placed by azimuth (0 = from camera side -Y, +90 = from +X / camera-right, -90 = from camera-left) and elevation."""
    az, el = math.radians(az_deg), math.radians(el_deg)
    t = Vector(target)
    loc = t + Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el))) * dist
    return area_light(kw.pop('name', 'Key'), loc, t, **kw)

def window_bars(light_ob, target=(0, 0, 0.05), frac=0.55, gap=0.012, n=1):
    """Mullion bars between the window light and the set: soft frame shadows like a real window."""
    blk = mat_simple('blocker', (0.02, 0.02, 0.02, 1), rough=1.0)
    L = light_ob.location; t = Vector(target); p = L.lerp(t, frac)
    d = (t - L).normalized(); rot = d.to_track_quat('-Z', 'Y').to_euler()
    obs = []
    # one vertical + one horizontal mullion (a cross), 25 mm wide
    for k, sz in enumerate([(0.025, 1.4, 0.01), (1.4, 0.025, 0.01)]):
        ob = box(f'Mullion{k}', sz, blk); ob.location = p; ob.rotation_euler = rot
        ob.visible_camera = False; obs.append(ob)
    return obs

def bounce_card(loc, target, size=(0.6, 0.8)):
    m = mat_simple('bounce', (0.85, 0.85, 0.85, 1), rough=1.0)
    ob = ground(m, size, name='Bounce'); ob.location = Vector(loc)
    d = Vector(target) - ob.location; ob.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    ob.visible_camera = False; return ob

def room_card(cam_ob, dist=0.6, size=(2.5, 1.8), shade=0.75):
    """Large off-white card behind the camera: the bright room a glass or steel object reflects. Not seen by camera."""
    bpy.context.view_layer.update()
    m = mat_simple('room', (shade, shade, shade * 0.97, 1), rough=1.0)
    ob = ground(m, size, name='RoomCard')
    back = (cam_ob.matrix_world.to_quaternion() @ Vector((0, 0, 1)))
    ob.location = cam_ob.location + back * dist
    ob.rotation_euler = (-back).to_track_quat('Z', 'Y').to_euler(); ob.visible_camera = False
    return ob

def camera(loc, target, focal=90, fstop=8.0, focus_obj=None, focus_dist=None, sensor=36, shift=(0, 0)):
    cd = bpy.data.cameras.new('Cam'); cd.lens = focal; cd.sensor_width = sensor; cd.sensor_fit = 'AUTO'
    cd.shift_x, cd.shift_y = shift
    ob = link(bpy.data.objects.new('Cam', cd)); ob.location = Vector(loc)
    d = Vector(target) - ob.location; ob.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop
    cd.dof.focus_distance = focus_dist if focus_dist else (Vector(target) - ob.location).length
    if focus_obj: cd.dof.focus_object = focus_obj
    bpy.context.scene.camera = ob; return ob

def cam_orbit(target, dist, az_deg, el_deg, **kw):
    az, el = math.radians(az_deg), math.radians(el_deg); t = Vector(target)
    loc = t + Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el))) * dist
    return camera(loc, t, **kw)

def render_settings(res, preset, exposure=0.0, look='Base Contrast', view='AgX'):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; cy = sc.cycles
    cy.device = 'CPU'
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 25 if preset == 'preview' else 100
    cy.use_adaptive_sampling = True
    cy.samples = 48 if preset == 'preview' else ARGS.samples
    cy.adaptive_threshold = 0.05 if preset == 'preview' else 0.015
    cy.use_denoising = True
    try: cy.denoiser = 'OPENIMAGEDENOISE'
    except TypeError: pass
    try: cy.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
    except Exception: pass
    cy.max_bounces = 10; cy.diffuse_bounces = 3; cy.glossy_bounces = 4; cy.transmission_bounces = 10
    cy.transparent_max_bounces = 8; cy.caustics_reflective = False; cy.caustics_refractive = False
    cy.blur_glossy = 1.0; cy.sample_clamp_indirect = 8.0
    vs = sc.view_settings
    vs.view_transform = view
    for cand in (f'AgX - {look}', look):
        try: vs.look = cand; break
        except TypeError: continue
    vs.exposure = exposure
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_depth = '8'
    sc.render.film_transparent = False

# ---------------------------------------------------------------- shots
def S_R1():
    """Hero: variety carton + 3 fanned sticks on pale oak desk by a window; tumbler, notebook, pen."""
    oak = mat_tex('oak', ARGS.assets, 'white_oak_veneer', scale=2.6, rough_mult=0.9, normal_strength=0.3, tint=(0.9, 0.95, 1.0, 1))
    ground(oak, (2.4, 2.4))
    plaster = mat_tex('plaster', ARGS.assets, 'white_plaster_02', scale=0.8, normal_strength=0.5, tint=(0.93, 0.92, 0.89, 1))
    wall(plaster, dist=0.55)
    c = build_carton('variety', 'Carton'); place(c, (-0.012, 0.0, 0), (0, 0, 18))
    sticks_row([0, 1, 2], 0.040, -0.062, -30, sep=0.036, stagger=-0.010, seed=1, dang=5.0)
    t = steel_tumbler(); t.location = (-0.115, 0.115, 0)
    notebook(loc=(-0.24 if ARGS.variant == 'h' else -0.34, -0.03, 0), rot=12)
    if ARGS.variant == 'h': pen(loc=(-0.11, -0.13, 0), rot=24)
    world_hdri(0.35, 120)
    k = key_from(-55, 35, 1.5, target=(0, 0, 0.05), size=(0.8, 1.0), power=300, kelvin=5200)
    window_bars(k, frac=0.45)
    bounce_card((0.35, -0.1, 0.12), (0, 0, 0.05))
    if ARGS.variant == 'v':
        cam = cam_orbit((-0.012, -0.035, 0.045), 0.80, 14, 15, focal=90, fstop=8.0); res = (2000, 2500)
    else:
        cam = cam_orbit((0.02, -0.03, 0.05), 0.82, 14, 15, focal=90, fstop=8.0); res = (3000, 2000)
    cam.data.dof.focus_distance = (cam.location - Vector((-0.005, -0.03, 0.06))).length
    return res, -1.5

def S_R2():
    """Range flat-lay: 3 single cartons face-up + 9 sticks in a grid, top-down 90 deg, 50 mm."""
    plaster = mat_tex('plaster', ARGS.assets, 'white_plaster_02', scale=1.0, normal_strength=0.25, tint=(1.08, 1.06, 1.02, 1), sat=0.5)
    ground(plaster, (2, 2))
    tags = [f[0].replace(' ', '') for f in B.FLAVOURS]
    pitch = 0.106
    for i, tg in enumerate(tags):
        c = build_carton(tg, f'Carton_{tg}')
        # lie the carton on its back: front faces up, top of carton toward +Y
        place(c, ((i - 1) * pitch, -0.012, B.CARTON_D * MM / 2), (-90, 0, 0))
        for r in range(3):
            stick_at(i, (i - 1) * pitch + (r - 1) * 0.035, -0.090, 0, f'Stick_{tg}_{r}', 10 * i + r, bend=0.2 * MM)
    # rotate sticks: they lie along Y already; fine
    world_hdri(0.4, 60)
    k = key_from(-40, 45, 1.4, target=(0, -0.02, 0), size=(1.2, 1.2), power=420, kelvin=5300)
    window_bars(k, frac=0.5)
    bounce_card((0.3, -0.3, 0.3), (0, 0, 0))
    camera((0, -0.025, 0.62), (0, -0.025, 0), focal=50, fstop=11.0)
    return (2400, 2400), -1.4

def S_R3():
    """Macro: stick top end (crimp, notch, mark) on dark slate, a small heap of neutral powder; warm raking hard light."""
    slate = mat_tex('slate', ARGS.assets, 'slate_floor', scale=2.5, rough_mult=1.0, normal_strength=0.8)
    ground(slate, (1, 1))
    stick_at(0, 0.0, 0.010, -28, 'Stick_nimbu', 7, bend=0.5 * MM, twist=0.04)
    a = math.radians(-28); along = Vector((-math.sin(a), math.cos(a), 0))
    top = Vector((0.0, 0.010, 0)) + along * (B.STICK_L * MM * 0.5)
    powder_pile(loc=(top.x - 0.028, top.y - 0.004, 0), radius=10 * MM, height=4 * MM, grains=700)
    world_hdri(0.12, 200)
    sun('Sun', -100, 20, strength=9.0, kelvin=4300, angle_deg=1.5)
    bounce_card((0.25, -0.15, 0.1), (0, 0, 0.0), size=(0.4, 0.3))
    tgt = top - along * 0.022 + Vector((-0.012, 0, 0.001))
    cam_orbit(tgt, 0.30, 15, 32, focal=100, fstop=5.6)
    return (2000, 2500), -1.0

def S_R4():
    """Desk at eye level, 40 mm: one stick beside a closed laptop edge and a glass of plain water."""
    oak = mat_tex('oak', ARGS.assets, 'white_oak_veneer', scale=2.6, rough_mult=0.9, normal_strength=0.3, tint=(0.9, 0.95, 1.0, 1))
    ground(oak, (3, 3))
    plaster = mat_tex('plaster', ARGS.assets, 'white_plaster_02', scale=0.8, normal_strength=0.5, tint=(0.93, 0.92, 0.89, 1))
    wall(plaster, dist=0.9)
    laptop_slab(loc=(-0.20, 0.10, 0), rot=-8)
    stick_at(1, 0.015, -0.015, -72, 'Stick_orange', 4, bend=0.5 * MM)
    g, w = drinking_glass(water=mat_water('water')); g.location = (0.12, 0.09, 0)
    if w: w.location = g.location
    world_hdri(0.4, 100)
    k = key_from(-55, 35, 1.8, target=(0, 0.05, 0.05), size=(1.3, 1.6), power=650, kelvin=5200)
    window_bars(k, frac=0.45)
    bounce_card((0.45, -0.2, 0.15), (0, 0, 0.05))
    cam = cam_orbit((0.01, 0.03, 0.03), 0.62, 6, 16, focal=40, fstop=4.0)
    room_card(cam)
    cam.data.dof.focus_distance = (cam.location - Vector((0.015, -0.015, 0.0))).length
    return (2560, 1440), -1.5

def S_R5():
    """Still life (bag kit, no bag): sticks on folded linen with the notebook and pen; 3/4, 50 mm."""
    oak = mat_tex('oak', ARGS.assets, 'white_oak_veneer', scale=2.6, rough_mult=0.9, normal_strength=0.3, tint=(0.9, 0.95, 1.0, 1))
    ground(oak, (2, 2))
    linen = mat_tex('linen', ARGS.assets, 'rough_linen', scale=7.0, normal_strength=1.2, tint=(1.3, 1.26, 1.16, 1), sat=0.0)
    cl = cloth('Linen', (0.36, 0.30), linen, loc=(0.03, 0.02, 0), rot=8, folds=7 * MM)
    notebook(loc=(-0.14, 0.05, 0), rot=-6)
    pen(loc=(-0.06, -0.06, 9 * MM), rot=70)
    z = 0.0075
    stick_at(2, 0.02, 0.02, 20, 'Stick_aampanna', 21, bend=1.5 * MM, lift=z)
    stick_at(0, 0.05, 0.00, 6, 'Stick_nimbu', 22, bend=1.2 * MM, lift=z + 0.0005)
    stick_at(1, 0.085, 0.005, -12, 'Stick_orange', 23, bend=1.6 * MM, lift=z + 0.0002)
    world_hdri(0.35, 140)
    k = key_from(-50, 38, 1.5, target=(0.03, 0.01, 0.0), size=(1.1, 1.3), power=480, kelvin=5300)
    window_bars(k, frac=0.45)
    bounce_card((0.35, -0.15, 0.12), (0, 0, 0.03))
    cam_orbit((0.04, 0.005, 0.01), 0.42, 8, 32, focal=50, fstop=5.6)
    return (2000, 2500), -1.5

def S_R7():
    """Prepared glass, out of focus (f/2, 85 mm) behind an unopened stick and a spoon. Liquid tint PROVISIONAL."""
    stone = mat_tex('marble', ARGS.assets, 'marble_01', scale=1.2, rough_mult=0.8, normal_strength=0.4)
    ground(stone, (2, 2))
    plaster = mat_tex('plaster', ARGS.assets, 'white_plaster_02', scale=0.8, normal_strength=0.5, tint=(0.93, 0.92, 0.89, 1))
    wall(plaster, dist=0.5)
    # very pale, conservative tint: "colour provisional, replace with sample"
    water = mat_water('drink_provisional', tint=hex_lin('#F3EFC8'), density=6.0)
    g, w = drinking_glass(water=water); g.location = (0.03, 0.10, 0)
    if w: w.location = g.location
    stick_at(0, -0.01, -0.03, -66, 'Stick_nimbu', 31, bend=0.6 * MM)
    spoon(loc=(0.075, -0.012, 0), rot=-150)
    world_hdri(0.35, 160)
    k = key_from(-85, 30, 1.5, target=(0, 0.04, 0.05), size=(1.0, 1.4), power=520, kelvin=5200)
    window_bars(k, frac=0.45)
    rim = area_light('Rim', (0.25, 0.55, 0.25), (0.03, 0.1, 0.06), size=(0.3, 0.5), power=60, kelvin=5600)
    bounce_card((0.35, -0.1, 0.12), (0, 0, 0.05))
    cam = cam_orbit((0.0, -0.005, 0.03), 0.44, 8, 17, focal=85, fstop=2.0)
    room_card(cam)
    cam.data.dof.focus_distance = (cam.location - Vector((-0.01, -0.03, 0.002))).length
    return (2000, 2500), -1.5

def S_R8():
    """Catalogue cut-out: variety carton front, plain warm-grey sweep, even soft light (the one plain shot)."""
    sweep_m = mat_simple('sweep', hex_lin('#CFCBC2'), rough=0.9)
    bm = bmesh.new()
    prof = [(-0.5 + i * 0.01, 0) for i in range(80)] + [(0.3 + 0.2 * math.sin(a / 40 * math.pi / 2), 0.2 - 0.2 * math.cos(a / 40 * math.pi / 2)) for a in range(1, 41)] + [(0.5, 0.2 + i * 0.02) for i in range(1, 40)]
    left = [bm.verts.new((-0.8, y, z)) for y, z in prof]; right = [bm.verts.new((0.8, y, z)) for y, z in prof]
    for i in range(len(prof) - 1):
        bm.faces.new([left[i], right[i], right[i + 1], left[i + 1]]).smooth = True
    me = bpy.data.meshes.new('Sweep'); bm.to_mesh(me); bm.free(); me.materials.append(sweep_m)
    link(bpy.data.objects.new('Sweep', me))
    c = build_carton('variety', 'Carton'); place(c, (0, 0, 0), (0, 0, 8))
    world_hdri(0.3, 0)
    key_from(-62, 35, 1.2, target=(0, 0, 0.06), size=(1.0, 1.2), power=300, kelvin=5400)
    key_from(75, 20, 1.2, target=(0, 0, 0.06), size=(1.0, 1.2), power=110, kelvin=5400, name='Fill')
    cam_orbit((0, 0, 0.057), 0.62, 0, 5, focal=100, fstop=11)
    return (2000, 2000), -1.2

def S_R9():
    """Flavour trio: three sticks laid parallel, staggered, on pale plaster; soft window light, 100 mm, high angle."""
    linen = mat_tex('linen', ARGS.assets, 'rough_linen', scale=6.0, normal_strength=1.0, tint=(1.12, 1.09, 1.02, 1), sat=0.0)
    ground(linen, (2, 2))
    for i in range(3):
        stick_at(i, (i - 1) * 0.040, (i - 1) * -0.014, (i - 1) * 3.0, f'Stick_{i}', 40 + i, bend=1.6 * MM, twist=0.06 * (1 - i))
    world_hdri(0.35, 60)
    k = key_from(-60, 35, 1.4, target=(0, 0, 0), size=(1.0, 1.3), power=430, kelvin=5200)
    window_bars(k, frac=0.5)
    bounce_card((0.3, -0.2, 0.2), (0, 0, 0))
    cam_orbit((0, -0.004, 0.0), 0.60, 0, 72, focal=100, fstop=8)
    return (2000, 2500), -1.4

METER = dict(R2=0.88, R8=0.84, R9=0.88, R5=0.9, R7=0.80)
SHOTS = dict(R1=S_R1, R2=S_R2, R3=S_R3, R4=S_R4, R5=S_R5, R7=S_R7, R8=S_R8, R9=S_R9)

def auto_exposure(tmp, target=None, iters=5):
    """Meter like a photographer exposing for the paper: set exposure so the 99th-percentile luminance of a
    quick low-res render lands at `target` (display-referred). Recorded in the log line."""
    import numpy as np
    target = target or ARGS.autoexp
    sc = bpy.context.scene; r = sc.render; cy = sc.cycles
    keep = (r.resolution_percentage, cy.samples, cy.use_denoising, r.filepath)
    r.resolution_percentage = 12; cy.samples = 24; cy.use_denoising = True
    for _ in range(iters):
        r.filepath = tmp; bpy.ops.render.render(write_still=True)
        im = bpy.data.images.load(tmp); px = np.array(im.pixels[:]).reshape(-1, 4)[:, :3]; bpy.data.images.remove(im)
        lum = px @ np.array([0.2126, 0.7152, 0.0722]); p = float(np.percentile(lum, 99.0))
        if p >= 0.985:   # clipped: the ratio says nothing, step down a full stop
            sc.view_settings.exposure -= 1.0; continue
        step = math.log2(max(1e-3, target) / max(1e-3, p)) * 1.4
        sc.view_settings.exposure += step
        if abs(step) < 0.05: break
    os.remove(tmp)
    r.resolution_percentage, cy.samples, cy.use_denoising, r.filepath = keep
    print(f'@@EXPOSURE {ARGS.shot} {sc.view_settings.exposure:.2f}')

def main(argv):
    global ARGS
    ap = argparse.ArgumentParser()
    ap.add_argument('--shot', required=True); ap.add_argument('--preset', default='preview')
    ap.add_argument('--out', required=True); ap.add_argument('--tex', required=True); ap.add_argument('--assets', required=True)
    ap.add_argument('--samples', type=int, default=256); ap.add_argument('--save-blend', default=None)
    ap.add_argument('--no-render', action='store_true'); ap.add_argument('--view', default='Khronos PBR Neutral'); ap.add_argument('--look', default='Base Contrast'); ap.add_argument('--variant', default='h'); ap.add_argument('--autoexp', type=float, default=0.93); ap.add_argument('--exp', type=float, default=None)
    ARGS = ap.parse_args(argv)
    reset()
    res, exposure = SHOTS[ARGS.shot]()
    if ARGS.shot in METER: ARGS.autoexp = METER[ARGS.shot]
    render_settings(res, ARGS.preset, exposure if ARGS.exp is None else ARGS.exp, view=ARGS.view, look=ARGS.look)
    if ARGS.autoexp: auto_exposure(ARGS.out + '.meter.png')
    if ARGS.save_blend: bpy.ops.wm.save_as_mainfile(filepath=ARGS.save_blend, copy=True)
    if ARGS.no_render: return
    bpy.context.scene.render.filepath = ARGS.out
    t0 = time.time(); bpy.ops.render.render(write_still=True)
    print(f'@@RENDER {ARGS.shot} {ARGS.preset} {res} {time.time() - t0:.1f}s -> {ARGS.out}')

if __name__ == '__main__':
    main(sys.argv[1:])
