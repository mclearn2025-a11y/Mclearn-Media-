"""The Weight of Truth - shared Blender scene (Operation 100-C3). Blender 5.3 as a Python module (pip: bpy).
Builds procedurally, with no downloaded models:
  * an unbranded luxury SUV: body, cabin with glass, grille, four turning wheels with rims, LED headlights,
    spot lights, tail/brake lights; the body rides on simple suspension (pitch/roll/bounce from speed and turns)
  * a wet night street, kerbs, street lamps, parking bays, and the McLearn Studios building with a lit sign
    and a theater entrance canopy; light rain streaks
No brand badge, no real manufacturer design, no people (faces come only from approved references).
"""
import bpy, math, mathutils, random

GOLD = (0.90, 0.72, 0.39, 1)

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.fps = 30
    return sc

def mat(name, color, rough=0.4, metal=0.0, emit=None, strength=0.0, alpha=1.0, transmission=0.0, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = color
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if coat: b.inputs['Coat Weight'].default_value = coat
    if transmission: b.inputs['Transmission Weight'].default_value = transmission
    if emit:
        b.inputs['Emission Color'].default_value = emit; b.inputs['Emission Strength'].default_value = strength
    if alpha < 1: b.inputs['Alpha'].default_value = alpha
    return m

def box(name, size, loc, m, bevel=0.0, parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        bv = o.modifiers.new('bevel', 'BEVEL'); bv.width = bevel; bv.segments = 4
    o.data.materials.append(m)
    if parent: o.parent = parent
    bpy.ops.object.shade_smooth()
    return o

def build_suv(paint=(0.02, 0.03, 0.06, 1)):
    """Returns (root, body, wheels, brake_mat). Root moves along the road; body rides on suspension."""
    root = bpy.data.objects.new('SUV_root', None); bpy.context.collection.objects.link(root)
    body = bpy.data.objects.new('SUV_body', None); bpy.context.collection.objects.link(body); body.parent = root
    P = mat('paint', paint, rough=0.18, metal=0.6, coat=1.0)
    G = mat('glass', (0.02, 0.025, 0.03, 1), rough=0.05, metal=0.2)
    C = mat('chrome', (0.8, 0.8, 0.82, 1), rough=0.08, metal=1.0)
    T = mat('trim', (0.01, 0.01, 0.012, 1), rough=0.5)
    HL = mat('headlight', (1, 1, 1, 1), emit=(0.85, 0.92, 1, 1), strength=30)
    BR = mat('brake', (0.3, 0.0, 0.0, 1), emit=(1, 0.02, 0.01, 1), strength=4)
    # lower body (length along -Y is the front), cabin, hood slope, roof, bumpers
    box('lower', (2.0, 4.9, 0.78), (0, 0, 0.78), P, 0.08, body)
    box('cabin', (1.86, 2.9, 0.62), (0, 0.45, 1.45), G, 0.10, body)
    box('roof', (1.80, 2.6, 0.08), (0, 0.50, 1.79), P, 0.04, body)
    box('hood', (1.94, 1.35, 0.14), (0, -1.70, 1.20), P, 0.06, body)
    box('grille', (1.15, 0.06, 0.42), (0, -2.46, 0.88), C, 0.02, body)
    box('bumper_f', (2.02, 0.22, 0.26), (0, -2.42, 0.48), T, 0.05, body)
    box('bumper_r', (2.02, 0.22, 0.26), (0, 2.42, 0.52), T, 0.05, body)
    box('sill_l', (0.06, 3.2, 0.12), (1.01, 0, 0.42), C, 0.02, body)
    box('sill_r', (0.06, 3.2, 0.12), (-1.01, 0, 0.42), C, 0.02, body)
    for x in (0.72, -0.72):
        box('hl', (0.42, 0.05, 0.09), (x, -2.46, 1.08), HL, 0.02, body)
        box('tl', (0.46, 0.05, 0.10), (x, 2.46, 1.10), BR, 0.02, body)
    box('tl_bar', (1.1, 0.04, 0.04), (0, 2.47, 1.10), BR, 0.01, body)
    for x in (0.55, -0.55):
        bpy.ops.object.light_add(type='SPOT', location=(x, -2.5, 1.05))
        s = bpy.context.object; s.data.energy = 2500; s.data.spot_size = math.radians(48); s.data.spot_blend = 0.6
        s.data.color = (0.9, 0.95, 1.0); s.rotation_euler = (math.radians(95), 0, 0); s.parent = body
    bpy.ops.object.light_add(type='POINT', location=(0, 2.7, 1.0))
    rl = bpy.context.object; rl.data.energy = 60; rl.data.color = (1, 0.05, 0.02); rl.parent = body; rl.name = 'brake_glow'
    wheels = []
    tyre = mat('tyre', (0.015, 0.015, 0.015, 1), rough=0.75)
    for x, y in ((0.93, -1.55), (-0.93, -1.55), (0.93, 1.55), (-0.93, 1.55)):
        hub = bpy.data.objects.new('wheel', None); bpy.context.collection.objects.link(hub)
        hub.location = (x, y, 0.40); hub.parent = root
        bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.40, depth=0.30, rotation=(0, math.radians(90), 0))
        t = bpy.context.object; t.data.materials.append(tyre); t.parent = hub; t.location = (0, 0, 0); bpy.ops.object.shade_smooth()
        for k in range(5):  # five-spoke rim, visible rotation
            a = k * 2 * math.pi / 5
            bpy.ops.mesh.primitive_cube_add(size=1, location=(math.copysign(0.16, x), 0, 0))
            sp = bpy.context.object; sp.scale = (0.03, 0.05, 0.30); sp.rotation_euler = (a, 0, 0)
            sp.data.materials.append(C); sp.parent = hub
        wheels.append(hub)
    return root, body, wheels, BR, rl

def build_world(rain=True, seed=7):
    random.seed(seed)
    w = bpy.data.worlds.new('night'); bpy.context.scene.world = w; w.use_nodes = True
    bg = w.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (0.004, 0.006, 0.014, 1); bg.inputs['Strength'].default_value = 1
    road = mat('wet_asphalt', (0.012, 0.012, 0.014, 1), rough=0.12)
    nt = road.node_tree; b = nt.nodes['Principled BSDF']
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.0
    ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].position = 0.45; ramp.color_ramp.elements[1].position = 0.6
    ramp.color_ramp.elements[0].color = (0.05, 0.05, 0.05, 1); ramp.color_ramp.elements[1].color = (0.45, 0.45, 0.45, 1)
    nt.links.new(nz.outputs['Fac'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], b.inputs['Roughness'])  # puddles
    bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, 0)); bpy.context.object.data.materials.append(road)
    line = mat('lane', (0.5, 0.45, 0.3, 1), rough=0.3)
    for y in range(-120, 60, 8):
        box('lane', (0.15, 3.0, 0.005), (3.2, y, 0.003), line)
    kerb = mat('kerb', (0.08, 0.08, 0.085, 1), rough=0.6)
    box('kerb_l', (0.35, 240, 0.16), (9.0, -40, 0.08), kerb); box('kerb_r', (0.35, 240, 0.16), (-2.6, -40, 0.08), kerb)
    box('lot', (30, 40, 0.02), (-18, -8, 0.01), mat('lot', (0.018, 0.018, 0.02, 1), rough=0.15))
    bay = mat('bay', (0.55, 0.55, 0.55, 1), rough=0.4)
    for i in range(7):
        box('bay', (0.1, 5.5, 0.006), (-9 - i * 3.0, -20, 0.02), bay)
    lamp = mat('lamp_pole', (0.05, 0.05, 0.06, 1), rough=0.4, metal=0.8)
    bulb = mat('lamp_bulb', (1, 0.8, 0.5, 1), emit=(1, 0.78, 0.45, 1), strength=25)
    for y in range(-110, 40, 22):
        for x in (10.0, -3.6):
            box('pole', (0.14, 0.14, 7.5), (x, y, 3.75), lamp)
            box('bulb', (0.6, 0.3, 0.1), (x + (-0.6 if x > 0 else 0.6), y, 7.45), bulb)
            bpy.ops.object.light_add(type='POINT', location=(x + (-0.8 if x > 0 else 0.8), y, 7.2))
            L = bpy.context.object; L.data.energy = 1800; L.data.color = (1, 0.78, 0.5); L.data.shadow_soft_size = 0.6
    # McLearn Studios building with theater canopy and lit sign
    wall = mat('building', (0.03, 0.035, 0.05, 1), rough=0.5)
    box('studio', (34, 16, 14), (-20, -46, 7), wall, 0.2)
    win = mat('windows', (0.9, 0.7, 0.4, 1), emit=(1, 0.75, 0.42, 1), strength=3)
    for i in range(9):
        for j in range(3):
            if random.random() < 0.7: box('win', (2.0, 0.05, 1.6), (-34 + i * 3.6, -37.9, 4 + j * 3.4), win)
    box('canopy', (12, 4, 0.5), (-14, -36, 4.2), wall, 0.1)
    glow = mat('canopy_glow', (1, 0.8, 0.5, 1), emit=(1, 0.78, 0.45, 1), strength=12)
    box('canopy_edge', (12.1, 0.08, 0.12), (-14, -34.0, 3.95), glow)
    box('doors', (5, 0.1, 3.2), (-14, -37.95, 1.6), mat('door_glass', (0.6, 0.45, 0.25, 1), emit=(1, 0.75, 0.4, 1), strength=2.5))
    bpy.ops.object.text_add(location=(-27, -37.8, 11.0), rotation=(math.radians(90), 0, 0))
    tx = bpy.context.object; tx.data.body = 'McLEARN STUDIOS'; tx.data.size = 2.1; tx.data.extrude = 0.05
    tx.data.materials.append(mat('sign', GOLD, emit=GOLD, strength=18))
    bpy.ops.object.light_add(type='AREA', location=(-14, -33.5, 3.6)); a = bpy.context.object
    a.data.energy = 1500; a.data.size = 10; a.data.color = (1, 0.8, 0.55); a.rotation_euler = (0, 0, 0)
    if rain:
        rm = mat('rain', (0.7, 0.75, 0.85, 1), emit=(0.6, 0.65, 0.8, 1), strength=0.6)
        for i in range(900):
            x = random.uniform(-30, 20); y = random.uniform(-90, 20); z = random.uniform(0.2, 12)
            bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z)); d = bpy.context.object
            d.scale = (0.006, 0.006, 0.35); d.rotation_euler = (math.radians(8), 0, 0); d.data.materials.append(rm)
            d.keyframe_insert('location', frame=1); d.location.z -= 60; d.keyframe_insert('location', frame=240)
            for fc in d.animation_data.action.fcurves if hasattr(d.animation_data.action, 'fcurves') else []:
                for k in fc.keyframe_points: k.interpolation = 'LINEAR'

def drive(root, body, wheels, path, brake=None, brake_light=None):
    """path: list of (frame, x, y, heading_deg). Keys position/heading, spins wheels by distance travelled,
    and adds suspension: nose dips when braking, body rolls in turns, small road bounce."""
    last = None; dist = 0.0; speeds = []
    for f, x, y, h in path:
        root.location = (x, y, 0); root.rotation_euler = (0, 0, math.radians(h))
        root.keyframe_insert('location', frame=f); root.keyframe_insert('rotation_euler', frame=f)
        if last:
            dseg = math.hypot(x - last[1], y - last[2]); dist += dseg; speeds.append((f, dseg / max(1, f - last[0])))
            turn = h - last[3]
        else: turn = 0
        for wh in wheels:
            wh.rotation_euler = (-dist / 0.40, 0, 0); wh.keyframe_insert('rotation_euler', frame=f)
        acc = 0 if len(speeds) < 2 else speeds[-1][1] - speeds[-2][1]
        body.rotation_euler = (math.radians(max(-1.8, min(1.8, acc * 40))), math.radians(max(-2.5, min(2.5, -turn * 0.35))), 0)
        body.location = (0, 0, 0.02 * math.sin(f * 0.9) + 0.01 * math.sin(f * 2.3))
        body.keyframe_insert('rotation_euler', frame=f); body.keyframe_insert('location', frame=f)
        last = (f, x, y, h)
    if brake:
        for f, on in brake:
            brake.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 14 if on else 4
            brake.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].keyframe_insert('default_value', frame=f)
            if brake_light: brake_light.data.energy = 400 if on else 60; brake_light.data.keyframe_insert('energy', frame=f)

def camera(keys, lens=35, track=None):
    bpy.ops.object.camera_add(); cam = bpy.context.object; bpy.context.scene.camera = cam; cam.data.lens = lens
    cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 2.8
    if track:
        c = cam.constraints.new('TRACK_TO'); c.target = track; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
        cam.data.dof.focus_object = track
    for f, loc in keys:
        cam.location = loc; cam.keyframe_insert('location', frame=f)
    return cam

def render_setup(W, H, frames, out, samples=24):
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = samples
    sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4; sc.cycles.caustics_reflective = False
    sc.cycles.caustics_refractive = False; sc.cycles.use_adaptive_sampling = True
    sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.resolution_percentage = 100
    sc.frame_start, sc.frame_end = 1, frames
    sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = out
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
    sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = 0.4
