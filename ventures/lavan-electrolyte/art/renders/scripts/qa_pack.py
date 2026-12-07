# review_shots.py needs a GPU (Workbench); this container has none, so the review sheet is rendered in Cycles:
# clay + wireframe overlay from 4 angles.
"""Asset QA for the pack meshes (blender-asset-qa): carton + one stick, numbers + review sheets.
python -I qa_pack.py <textures dir> <polyhaven dir> <out dir>"""
import sys, os, json, argparse
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
SK = os.path.join(HERE, '../../../../../.claude/skills/blender-asset-qa/scripts'); sys.path.insert(0, os.path.abspath(SK))
import bpy, math, lavan_scene as L, qa_check
from mathutils import Vector
tex, assets, out = sys.argv[1:4]
L.ARGS = argparse.Namespace(tex=tex, assets=assets, samples=64, autoexp=0.9, variant='h')
res = {}
def sheet(name, path):
    from PIL import Image
    ob = bpy.data.objects[name]
    m = bpy.data.materials.new('clay_wire'); nt = m.node_tree; p = L.principled(m)
    p.inputs['Base Color'].default_value = (0.6, 0.62, 0.66, 1); p.inputs['Roughness'].default_value = 0.6
    wf = nt.nodes.new('ShaderNodeWireframe'); wf.use_pixel_size = True; wf.inputs['Size'].default_value = 1.0
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value = (0.02, 0.02, 0.02, 1)
    mix = nt.nodes.new('ShaderNodeMixShader'); out_n = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
    nt.links.new(wf.outputs[0], mix.inputs[0]); nt.links.new(p.outputs[0], mix.inputs[1]); nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out_n.inputs['Surface'])
    for i in range(len(ob.data.materials)): ob.data.materials[i] = m
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.node_tree.nodes['Background'].inputs[1].default_value = 1.0
    L.area_light('K', (-0.4, -0.5, 0.6), (0, 0, 0.03), size=(0.5, 0.5), power=40)
    bpy.context.view_layer.update()
    ctr = sum((ob.matrix_world @ Vector(c) for c in ob.bound_box), Vector()) / 8
    rad = max(ob.dimensions) * 0.62
    tiles = []
    for i, (az, el) in enumerate([(0, 5), (90, 5), (0, 89), (35, 30)]):
        cam = L.cam_orbit(ctr, rad / math.tan(math.radians(14)), az, el, focal=70, fstop=64)
        L.render_settings((600, 600), 'final', -2.0, view='Standard'); sc = bpy.context.scene; sc.cycles.samples = 24
        sc.render.filepath = path + f'.{i}.png'; bpy.ops.render.render(write_still=True); tiles.append(path + f'.{i}.png')
        bpy.data.objects.remove(cam)
    ims = [Image.open(t) for t in tiles]; S = Image.new('RGB', (1200, 1200), 'white')
    for i, im in enumerate(ims): S.paste(im.convert('RGB'), ((i % 2) * 600, (i // 2) * 600)); os.remove(tiles[i])
    S.save(path)
L.reset(); c = L.build_carton('variety', 'Carton')
res['carton'] = qa_check.run(objects=['Carton'], profile='render', eps=0.0002, tol=0.0005)
res['carton']['dimensions_mm'] = [round(v * 1000, 2) for v in c.dimensions]
sheet('Carton', os.path.join(out, 'qa_carton_sheet.png'))
L.reset(); s = L.build_stick(0, 'Stick', seed=1, bend=0.6 * L.MM)
res['stick'] = qa_check.run(objects=['Stick'], profile='render', eps=0.0002, tol=0.0005)
res['stick']['dimensions_mm'] = [round(v * 1000, 2) for v in s.dimensions]
sheet('Stick', os.path.join(out, 'qa_stick_sheet.png'))
json.dump(res, open(os.path.join(out, 'qa_pack.json'), 'w'), indent=1, default=str)
for k, v in res.items():
    print(k, 'pass', v.get('pass'), 'errors', v.get('errors'), 'warnings', v.get('warnings'), 'dims', v['dimensions_mm'], 'tris', {o: d['tris'] for o, d in v['objects'].items()})
