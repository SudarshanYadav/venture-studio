"""Home-page proposal renders (RENDERS of the planned pack A, not photographs; label "Render" wherever shown). INTERNAL CONCEPT.
Reuses art/pack-a/scripts/pack_a_scene.py (carton A, sticks, light) and art/renders/scripts/lavan_scene.py.

python -I hp_scene.py --shot H1 --preset final --out H1.png --tex <pack_a_art out dir> --assets <polyhaven dir> --samples 96
Shots:
  H1  desktop hero 16:9: open nimbu carton (lid tracker up, 30 sticks), closed orange carton, two loose sticks, steel tumbler,
      pale oak desk by a window; products in the right 60% so the headline can sit on the calm left side. 85 mm, 3/4, 15 deg.
  H1m mobile hero 4:5: same set, products in the lower 60%, wall above for the headline. 70 mm, 18 deg.
  H2  flavour system flat-lay 1:1: three pack-A sticks (nimbu, orange, aam panna) parallel on oak, 90 deg top-down, 50 mm.
"""
import bpy, math, os, sys, argparse, time
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__))
PA_DIR = os.path.abspath(os.path.join(HERE, '../../../pack-a/scripts'))
sys.path.insert(0, PA_DIR)
import pack_a_scene as PA
L = PA.L; B = PA.B; MM = PA.MM

def oak_room(wall_dist=0.5):
    oak = L.mat_tex('oak', PA.ARGS.assets, 'white_oak_veneer', scale=2.6, rough_mult=0.9, normal_strength=0.25, tint=(0.92, 0.95, 1.0, 1))
    L.ground(oak, (3, 3))
    wallm = L.mat_tex('plaster', PA.ARGS.assets, 'white_plaster_02', scale=0.8, normal_strength=0.45, tint=(0.95, 0.94, 0.91, 1))
    L.wall(wallm, dist=wall_dist)

def window_key(target, az=-62, el=32, power=620, size=(1.3, 1.6)):
    k = L.key_from(az, el, 1.8, target=target, size=size, power=power, kelvin=5200)
    L.world_hdri(0.4, 100); L.window_bars(k, target=target, frac=0.45)
    L.bounce_card((0.45, -0.2, 0.15), target)
    return k

def hero_set():
    oak_room(0.42)
    c, lid = PA.build_carton_a('nimbu', 'CartonOpen', open_=True, lid_deg=112)
    c.location = (0.0, 0.0, 0); c.rotation_euler = (0, 0, math.radians(-16))
    for s in PA.sticks_inside(0, c): s.parent = c
    c2, _ = PA.build_carton_a('orange', 'CartonClosed'); c2.location = (0.10, 0.075, 0); c2.rotation_euler = (0, 0, math.radians(22))
    L.stick_at(1, -0.085, -0.060, 58, 'L1', 4, bend=0.6 * MM)
    L.stick_at(2, -0.030, -0.095, 74, 'L2', 7, bend=0.7 * MM)
    t = L.steel_tumbler(); t.location = (0.205, 0.12, 0)
    window_key((0.03, 0.02, 0.06))

def S_H1():
    hero_set()
    cam = L.cam_orbit((-0.06, 0.0, 0.06), 1.12, -10, 15, focal=85, fstop=8.0)
    L.room_card(cam)
    cam.data.dof.focus_distance = (cam.location - Vector((0.01, -0.02, 0.07))).length
    return (2560, 1440), -1.4

def S_H1m():
    hero_set()
    cam = L.cam_orbit((0.0, -0.015, 0.075), 0.80, -10, 18, focal=70, fstop=8.0, shift=(0.0, 0.21))
    L.room_card(cam)
    cam.data.dof.focus_distance = (cam.location - Vector((0.01, -0.02, 0.07))).length
    return (1600, 2000), -1.4

def S_H2():
    oak_room(1.5)
    for i, ang in enumerate((0.6, -0.8, 0.9)):
        L.stick_at(i, (i - 1) * 0.05, (i - 1) * 0.006 - 0.004, ang, f'F{i}', 11 + i, bend=0.5 * MM)
    k = L.key_from(-45, 42, 1.8, target=(0, 0, 0), size=(1.2, 1.4), power=560, kelvin=5200)
    L.world_hdri(0.4, 100); L.bounce_card((0.4, 0.2, 0.25), (0, 0, 0))
    cam = L.cam_orbit((0.0, 0.0, 0.0), 0.31, 0.01, 89.5, focal=50, fstop=11.0)
    return (2000, 2000), -1.3

SHOTS = dict(H1=S_H1, H1m=S_H1m, H2=S_H2)
METER = dict(H1=0.9, H1m=0.9, H2=0.88)

def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--shot', required=True); ap.add_argument('--preset', default='preview'); ap.add_argument('--out', required=True)
    ap.add_argument('--tex', required=True); ap.add_argument('--assets', required=True); ap.add_argument('--samples', type=int, default=96)
    a = ap.parse_args(argv)
    PA.ARGS = a
    L.ARGS = argparse.Namespace(tex=a.tex, assets=a.assets, samples=a.samples, variant='h', shot=a.shot, autoexp=METER[a.shot])
    PA.stick_tex_links(); L.reset()
    res, exp = SHOTS[a.shot]()
    L.render_settings(res, a.preset, exp, view='Khronos PBR Neutral', look='None')
    L.auto_exposure(a.out + '.meter.png')
    bpy.context.scene.render.filepath = a.out
    t0 = time.time(); bpy.ops.render.render(write_still=True)
    print(f'@@RENDER {a.shot} {a.preset} {res} {time.time() - t0:.1f}s -> {a.out}')

if __name__ == '__main__':
    main(sys.argv[1:])
