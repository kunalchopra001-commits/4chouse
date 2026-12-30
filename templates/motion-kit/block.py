"""Blender blocking, code only: reads <job>/shot.json, builds grey boxes, one camera and one key light.
Writes <job>/blocking.json (every frame's camera, focus and object positions, used by the final render)
and, unless --no-video, <job>/blocking.mp4 (the rough grey version to approve first).

Setup:  python3 -m venv /tmp/bl && /tmp/bl/bin/pip install bpy     (needs Python 3.13 for bpy 5.x)
Usage:  /tmp/bl/bin/python block.py <job_dir> [--no-video] [--draft] [--from 3 --to 8] [--keep-frames]
        The camera is always baked for the whole film (about a second). The grey video takes about 0.7 s a frame,
        so use --draft (every 2nd frame) or --from/--to (seconds) while adjusting.
Axes in shot.json: x right, y up, z towards the viewer, metres and seconds.
"""
import bpy, json, sys, os, math, subprocess, shutil
from mathutils import Matrix, Vector

job = os.path.abspath(sys.argv[1]); video = "--no-video" not in sys.argv
arg = lambda n, d: float(sys.argv[sys.argv.index(n) + 1]) if n in sys.argv else d
S = json.load(open(f"{job}/shot.json")); fps = S["fps"]; N = round(S["duration"] * fps)
W, H = S.get("size", [540, 960])
C = Matrix(((1,0,0,0),(0,0,1,0),(0,-1,0,0),(0,0,0,1)))      # Blender (z up) -> Three.js (y up)
b = lambda p: Vector((p[0], -p[2], p[1]))                  # Three.js point -> Blender

# name used in shot.json -> (Blender interpolation, easing)
EASE = {"linear": ("LINEAR", "AUTO"), "smooth": ("CUBIC", "EASE_IN_OUT"), "out": ("EXPO", "EASE_OUT"),
        "in": ("CUBIC", "EASE_IN"), "overshoot": ("BACK", "EASE_OUT"), "whip": ("QUINT", "EASE_IN_OUT"), "hold": ("CONSTANT", "AUTO")}

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.fps = fps; sc.frame_start = 0; sc.frame_end = N - 1

def curves(idb):
    ad = idb.animation_data
    return [f for l in ad.action.layers for s in l.strips for f in s.channelbag(ad.action_slot).fcurves]

def animate(idb, path, keys, get):
    """key every value, then set how each move arrives ("ease" on a key describes the move INTO it)"""
    for k in keys:
        setattr(idb, path, get(k)); idb.keyframe_insert(path, frame=k["t"] * fps)
    for f in curves(idb):
        if f.data_path != path: continue
        for i in range(1, len(keys)):
            p = f.keyframe_points[i - 1]
            p.interpolation, p.easing = EASE[keys[i].get("ease", "smooth")]
            if "amount" in keys[i]: p.back = keys[i]["amount"]

def mat(name, v):
    m = bpy.data.materials.new(name); m.use_nodes = True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (v, v, v, 1); return m

objs = {}
for o in S.get("blocks", []):
    x, y, z = o["size"]
    bpy.ops.mesh.primitive_cube_add(size=1); ob = bpy.context.object; ob.name = o["name"]
    ob.data.transform(Matrix.Translation((0, 0, .5))); ob.scale = (x, z, y)       # origin sits on the floor
    ob.data.materials.append(mat(o["name"], o.get("grey", .5)))
    keys = o.get("keys") or [{"t": 0, "at": o["at"]}]
    animate(ob, "location", keys, lambda k: b(k["at"]))
    if any("turn" in k for k in keys): animate(ob, "rotation_euler", keys, lambda k: (0, 0, math.radians(k.get("turn", 0))))
    objs[o["name"]] = ob
bpy.ops.mesh.primitive_plane_add(size=80); bpy.context.object.data.materials.append(mat("floor", .3))

cd = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cd); sc.collection.objects.link(cam); sc.camera = cam
tgt = bpy.data.objects.new("look", None); sc.collection.objects.link(tgt)
cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36
K = S["camera"]["keys"]
animate(cam, "location", K, lambda k: b(k["at"])); animate(tgt, "location", K, lambda k: b(k["look"]))
animate(cd, "lens", K, lambda k: k.get("lens", 35))
c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"

L = S.get("key_light", {"at": [4, 6, 4], "look": [0, 0, 0]})
ld = bpy.data.lights.new("key", "SPOT"); ld.energy = L.get("power", 1500); ld.spot_size = math.radians(L.get("angle", 60)); ld.shadow_soft_size = L.get("size", .3)
lo = bpy.data.objects.new("key", ld); sc.collection.objects.link(lo); lo.location = b(L["at"])
lo.rotation_euler = (b(L["look"]) - b(L["at"])).to_track_quat("-Z", "Y").to_euler()
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (.5, .55, .6, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .35

r5 = lambda v: [round(a, 5) for a in v]
out = {"fps": fps, "frames": N, "key_light": L, "camera": [], "objects": {n: [] for n in objs}}
focus = S["camera"].get("focus")
for f in range(N):
    sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
    m = C @ cam.evaluated_get(dg).matrix_world; q = m.to_quaternion(); p = m.to_translation()
    look = objs[focus].evaluated_get(dg).matrix_world @ Vector((0, 0, .5)) if focus else tgt.evaluated_get(dg).matrix_world.translation
    fwd = q @ Vector((0, 0, -1))
    out["camera"].append({"p": r5(p), "q": r5((q.x, q.y, q.z, q.w)), "fov": round(math.degrees(2 * math.atan(18 / cam.data.evaluated_get(dg).lens)), 4),
                          "focus": round((C @ look - p).dot(fwd), 4)})
    for n, ob in objs.items():
        e = ob.evaluated_get(dg).matrix_world; t = C @ e.translation
        out["objects"][n].append(r5(t) + [round(e.to_euler().z, 5)])
json.dump(out, open(f"{job}/blocking.json", "w"), separators=(",", ":"))
print("camera and moves baked:", N, "frames")

if video:
    d = f"{job}/blocking.fr"; shutil.rmtree(d, ignore_errors=True)
    r = sc.render; r.engine = "CYCLES"; sc.cycles.samples = 12; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 2
    r.resolution_x, r.resolution_y, r.filepath = W // 2, H // 2, d + "/"; r.image_settings.file_format = "PNG"
    step = 2 if "--draft" in sys.argv else 1; r.use_persistent_data = True
    sc.frame_start = round(arg("--from", 0) * fps); sc.frame_end = min(N, round(arg("--to", S["duration"]) * fps)) - 1; sc.frame_step = step
    bpy.ops.render.render(animation=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(fps / step), "-pattern_type", "glob", "-i", d + "/*.png", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", f"{job}/blocking.mp4"], check=True)
    if "--keep-frames" not in sys.argv: shutil.rmtree(d)
    print("grey version:", f"{job}/blocking.mp4")
