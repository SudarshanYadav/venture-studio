"""blender-asset-qa on the Pack A carton (closed and open states) and the lid.
python -I qa_pack_a.py <tex dir> <polyhaven dir> <out dir>"""
import sys, os, json, argparse, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
SK = os.path.join(HERE, '../../../../../.claude/skills/blender-asset-qa/scripts'); sys.path.insert(0, os.path.abspath(SK))
import bpy, qa_check, pack_a_scene as A, lavan_scene as L
tex, assets, out = sys.argv[1:4]
A.ARGS = argparse.Namespace(tex=tex, assets=assets, samples=32)
L.ARGS = argparse.Namespace(tex=tex, assets=assets, samples=32, variant='h', shot='QA', autoexp=0.9)
res = {}
for state, op in (('closed', False), ('open', True)):
    L.reset(); body, lid = A.build_carton_a('nimbu', 'Carton', open_=op, lid_deg=112 if op else 0)
    bpy.context.view_layer.update()
    r = qa_check.run(objects=['Carton', 'Carton_lid'], profile='render', eps=0.0001, tol=0.0003)
    # overall extents of body + lid (closed): expect 81 x 66 x 114 mm
    from mathutils import Vector
    pts = [o.matrix_world @ Vector(c) for o in (body, lid) for c in o.bound_box]
    ext = [round((max(p[i] for p in pts) - min(p[i] for p in pts)) * 1000, 2) for i in range(3)]
    r['extents_mm_xyz'] = ext
    res[state] = r
json.dump(res, open(os.path.join(out, 'qa_pack_a.json'), 'w'), indent=1, default=str)
for k, v in res.items():
    print('@@QA', k, 'pass', v.get('pass'), 'errors', v.get('errors'), 'warnings', v.get('warnings'), 'extents', v['extents_mm_xyz'])
