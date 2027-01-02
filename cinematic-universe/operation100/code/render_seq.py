#!/usr/bin/env python3
"""Render Operation 100 vehicle scenes with Blender (bpy 5.3, Cycles CPU).
Usage: render_seq.py seq01|seq03 16x9|9x16 OUT_DIR [--scale 0.5] [--samples 24] [--frames N] [--test]
Writes PNG frames to OUT_DIR/frames/ then the caller encodes with ffmpeg. Refuses a non-empty OUT_DIR."""
import argparse, math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import bpy, scene_common as S

def smooth_path(ctrl, frames):
    """Catmull-Rom through control points (x, y); eased so the car slows where the points bunch up.
    Returns [(frame, x, y, heading_deg)] with heading from the travel direction (front faces -Y at 0 deg)."""
    pts = [ctrl[0]] + ctrl + [ctrl[-1]]
    def cr(p0, p1, p2, p3, t):
        return tuple(0.5 * ((2 * p1[i]) + (-p0[i] + p2[i]) * t + (2 * p0[i] - 5 * p1[i] + 4 * p2[i] - p3[i]) * t * t
                             + (-p0[i] + 3 * p1[i] - 3 * p2[i] + p3[i]) * t ** 3) for i in range(2))
    dense = []
    for i in range(1, len(pts) - 2):
        for k in range(40): dense.append(cr(pts[i - 1], pts[i], pts[i + 1], pts[i + 2], k / 40))
    dense.append(ctrl[-1])
    out = []
    for f in range(1, frames + 1):
        u = (f - 1) / (frames - 1); u = u if ease is None else ease(u)
        j = min(len(dense) - 2, int(u * (len(dense) - 1))); x, y = dense[j]; nx, ny = dense[j + 1]
        dx, dy = nx - x, ny - y
        h = math.degrees(math.atan2(dx, -dy)) if (dx or dy) else (out[-1][3] if out else 0)
        if out:
            while h - out[-1][3] > 180: h -= 360
            while h - out[-1][3] < -180: h += 360
        out.append((f, x, y, h))
    return out

ease = None
ap = argparse.ArgumentParser(); ap.add_argument('seq'); ap.add_argument('aspect'); ap.add_argument('out')
ap.add_argument('--scale', type=float, default=0.5); ap.add_argument('--samples', type=int, default=24)
ap.add_argument('--frames', type=int, default=0); ap.add_argument('--test', action='store_true')
a = ap.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])
out = pathlib.Path(a.out)
if out.exists() and any(out.iterdir()): sys.exit(f'REFUSED: {out} not empty')
out.mkdir(parents=True, exist_ok=True)
W, H = (1920, 1080) if a.aspect == '16x9' else (1080, 1920)
S.reset(); S.build_world(rain=True)
root, body, wheels, brake, brake_light = S.build_suv()

if a.seq == 'seq01':          # 6.5 s: approach on the wet street toward McLearn Studios, chase then front-low
    N = 195
    ease = lambda u: u
    path = smooth_path([(3.0, 45), (3.0, 25), (3.1, 8), (3.0, -6)], N)
    S.drive(root, body, wheels, path)
    tgt = bpy.data.objects.new('aim', None); bpy.context.collection.objects.link(tgt); tgt.parent = root; tgt.location = (0, -1.0, 1.0)
    keys = []
    for f, x, y, h in path[::6] + [path[-1]]:
        u = (f - 1) / (N - 1)
        if a.aspect == '16x9':  # rear 3/4 chase that swings to a low front 3/4 as the studio sign comes into view
            ang = math.radians(150 - 110 * u); r = 8.5 - 2.0 * u
            keys.append((f, (x + r * math.sin(ang), y - r * math.cos(ang), 1.4 - 0.6 * u)))
        else:                   # vertical: taller, closer, higher chase so the SUV fills the portrait frame
            ang = math.radians(160 - 100 * u); r = 7.0 - 1.5 * u
            keys.append((f, (x + r * math.sin(ang), y - r * math.cos(ang), 2.0 - 0.8 * u)))
    S.camera(keys, lens=32 if a.aspect == '16x9' else 26, track=tgt)
elif a.seq == 'seq03':        # 10 s: slows, turns into the studio lot, pulls into the bay by the theater canopy, brakes, parks
    N = 300
    ease = lambda u: 1 - (1 - u) ** 2.2            # decelerating the whole way
    path = smooth_path([(3.0, 22), (3.0, 4), (2.2, -8), (-3.5, -14.5), (-10.0, -16.5), (-14.0, -19.0), (-14.6, -22.0)], N)
    S.drive(root, body, wheels, path)
    bn = brake.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    for f, v in ((1, 4), (120, 4), (135, 14), (300, 14)):
        bn.default_value = v; bn.keyframe_insert('default_value', frame=f)
    for f, v in ((1, 60), (120, 60), (135, 450), (300, 450)):
        brake_light.data.energy = v; brake_light.data.keyframe_insert('energy', frame=f)
    tgt = bpy.data.objects.new('aim', None); bpy.context.collection.objects.link(tgt); tgt.parent = root; tgt.location = (0, 0, 0.9)
    if a.aspect == '16x9':    # slow crane from high over the street down to the canopy, holding the SUV
        S.camera([(1, (12, 6, 9)), (150, (8, -4, 6)), (300, (4.5, -12, 2.6))], lens=28, track=tgt)
    else:
        S.camera([(1, (9, 0, 11)), (150, (5, -8, 7)), (300, (1.5, -14, 3.2))], lens=22, track=tgt)
else:
    sys.exit('unknown seq')

frames = a.frames or N
if a.test: frames = 1; bpy.context.scene.frame_set(N // 2)
S.render_setup(int(W * a.scale), int(H * a.scale), frames, str(out / 'frames' / 'f_'), samples=a.samples)
if a.test:
    bpy.context.scene.frame_start = bpy.context.scene.frame_end = N // 2
bpy.ops.render.render(animation=True)
print('RENDER_DONE', a.seq, a.aspect, frames)
