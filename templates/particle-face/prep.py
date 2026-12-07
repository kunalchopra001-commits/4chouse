#!/usr/bin/env python3
"""Particle-face template, step 1: turn a face photo + voiceover into particle and rig data.

usage: python3 prep.py <job_dir>
The job folder must contain:
  face.png     front-on portrait, plain dark background, mouth closed (9:16 works best)
  vo.mp3       the voiceover
  words.json   [[word, start_s, end_s], ...] from the ElevenLabs word timings (spell numbers as words)
  config.json  scenes, captions, camera, labels (see README.md)
Writes into the job folder: particles.bin, rig.json, env48.json.
Needs: pip install mediapipe scipy numpy pillow; apt-get install libegl1 libgles2 (MediaPipe on Linux).
Models are downloaded once into ~/.cache/4c-particle-face/.
"""
import json, math, os, subprocess, sys, urllib.request
import numpy as np
from PIL import Image, ImageFilter

JOB = sys.argv[1]
CACHE = os.path.expanduser('~/.cache/4c-particle-face')
MODELS = {
    'face_landmarker.task': 'https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/latest/face_landmarker.task',
    'selfie_multiclass.tflite': 'https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_multiclass_256x256/float32/latest/selfie_multiclass_256x256.tflite',
}
os.makedirs(CACHE, exist_ok=True)
for f, u in MODELS.items():
    p = os.path.join(CACHE, f)
    if not os.path.exists(p):
        print('downloading', f); urllib.request.urlretrieve(u, p)

cfg = json.load(open(os.path.join(JOB, 'config.json')))
P = cfg.get('particles', {})
N_FACE, N_HAIR, N_BODY = P.get('face', 56000), P.get('hair', 10000), P.get('body', 11000)
rng = np.random.default_rng(cfg.get('seed', 1234))

# ---------- landmarks + segmentation ----------
import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
CPU = mpt.BaseOptions.Delegate.CPU
img_path = os.path.join(JOB, 'face.png')
mimg = mp.Image.create_from_file(img_path)
W, H = mimg.width, mimg.height
fl = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
    base_options=mpt.BaseOptions(model_asset_path=os.path.join(CACHE, 'face_landmarker.task'), delegate=CPU), num_faces=1))
res = fl.detect(mimg)
if not res.face_landmarks: sys.exit('no face found in face.png')
LM = np.array([[p.x * W, p.y * H, p.z * W] for p in res.face_landmarks[0]])  # image px; z toward camera is negative
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=mpt.BaseOptions(model_asset_path=os.path.join(CACHE, 'selfie_multiclass.tflite'), delegate=CPU),
    output_confidence_masks=True))
conf = np.stack([c.numpy_view().reshape(H, W) for c in seg.segment(mimg).confidence_masks])
CAT = conf.argmax(0)  # 0 bg, 1 hair, 2 body skin, 3 face skin, 4 clothes, 5 other

# ---------- image -> screen mapping (540x960, world units = px / PX) ----------
PX = 97.7
face_w = LM[454, 0] - LM[234, 0]
S = cfg.get('face_width_px', 330) / face_w          # image px -> screen px
nose = LM[1]
ax, ay = cfg.get('nose_screen', [270, 440])
to_sx = lambda ix: ax + (ix - nose[0]) * S
to_sy = lambda iy: ay + (iy - nose[1]) * S
wx = lambda ix: (to_sx(ix) - 270) / PX
wy = lambda iy: -(to_sy(iy) - 480) / PX
wz = lambda iz: -(iz - nose[2] * 0.0) * S / PX * 0.9  # mediapipe z: negative = nearer

im = Image.open(img_path).convert('RGB')
lum = np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(1.2)), dtype=np.float32) / 255.0
from scipy import ndimage as ndi

# ---------- triangulation of the landmarks ----------
from scipy.spatial import Delaunay, cKDTree
tri = Delaunay(LM[:, :2])
TRIS = tri.simplices
INNER = {78, 191, 80, 81, 82, 13, 312, 311, 310, 415, 308, 95, 88, 178, 87, 14, 317, 402, 318, 324, 61, 291}
mouth_tri = np.array([all(v in INNER for v in t) for t in TRIS])
kd = cKDTree(LM[:, :2])
chin_y = LM[152, 1]

# ---------- tone maps: stretch contrast inside each region, boost local detail ----------
def tone(mask, lo=2, hi=99.5, gamma=1.0, detail=0.0):
    L = lum
    if detail: L = np.clip(L + detail * (L - ndi.gaussian_filter(L, 14)), 0, 1)
    a, b = np.percentile(L[mask], [lo, hi])
    return np.clip((L - a) / max(1e-3, b - a), 0, 1) ** gamma
M_FACE, M_HAIR, M_BODY = CAT == 3, CAT == 1, (CAT == 2) | (CAT == 4)
T_FACE = tone(M_FACE, 1, 99.7, 1.25, 0.9)
T_HAIR = tone(M_HAIR, 3, 99.5, 1.1, 1.2)
T_BODY = tone(M_BODY, 2, 99.5, 0.95, 0.5)

# ordered dither (8x8 Bayer) on a jittered grid: even density, no salt-and-pepper noise
B8 = np.array([[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],
               [3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],[15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]]) / 64 + 1 / 128
def sample(mask, prob, n):
    p = prob[mask]; need = mask.sum() * p.mean()
    step = max(0.8, math.sqrt(need / n))
    for _ in range(4):
        gy, gx = np.mgrid[0:int(H / step), 0:int(W / step)]
        xs = ((gx + 0.5 + (rng.random(gx.shape) - .5) * 0.7) * step).clip(0, W - 1)
        ys = ((gy + 0.5 + (rng.random(gy.shape) - .5) * 0.7) * step).clip(0, H - 1)
        ix, iy = xs.astype(int), ys.astype(int)
        keep = mask[iy, ix] & (B8[gy % 8, gx % 8] < prob[iy, ix])
        k = keep.sum()
        if abs(k - n) / n < 0.04: break
        step *= math.sqrt(k / n)
    xs, ys = xs[keep], ys[keep]
    if len(xs) > n: idx = rng.choice(len(xs), n, replace=False); xs, ys = xs[idx], ys[idx]
    return xs, ys

fxs, fys = sample(M_FACE, 0.12 + 0.88 * T_FACE, N_FACE)
bxs, bys = sample(M_BODY & (np.mgrid[0:H, 0:W][0] > chin_y - 40), 0.1 + 0.9 * T_BODY, N_BODY)

# hair: short strands that follow the local hair direction (structure tensor of the image)
gl = ndi.gaussian_filter(lum, 1.0)
gx_, gy_ = ndi.sobel(gl, 1), ndi.sobel(gl, 0)
Jxx, Jyy, Jxy = (ndi.gaussian_filter(v, 6) for v in (gx_ * gx_, gy_ * gy_, gx_ * gy_))
ang = 0.5 * np.arctan2(2 * Jxy, Jxx - Jyy) + np.pi / 2          # along the strands, not across
SEG = 6
sx_, sy_ = sample(M_HAIR, 0.25 + 0.75 * T_HAIR, max(1, N_HAIR // SEG))
hx, hy = [], []
for x0, y0 in zip(sx_, sy_):
    x, y = x0, y0
    for s in range(SEG):
        a = ang[int(y), int(x)]; dx, dy = math.cos(a), math.sin(a)
        if dy > 0: dx, dy = -dx, -dy                                # step up and back, the way slicked hair flows
        hx.append(x); hy.append(y)
        x = min(W - 1, max(0, x + dx * 2.2)); y = min(H - 1, max(0, y + dy * 2.2))
hxs, hys = np.array(hx), np.array(hy)

# ---------- depth: follow the landmark surface, curve away behind the mesh edge ----------
def surf_z(ix, iy):
    d, nn = kd.query([ix, iy], k=6)
    w = 1 / (d + 3); z = (w * LM[nn, 2]).sum() / w.sum()
    return wz(z), d[0]

rows = []
def add(xs, ys, grp):
    simp = tri.find_simplex(np.stack([xs, ys], 1)) if grp == 0 else np.full(len(xs), -1)
    T = {0: T_FACE, 1: T_HAIR, 2: T_BODY}[grp]
    for ix, iy, s in zip(xs, ys, simp):
        L = float(T[int(iy), int(ix)])
        b0 = b1 = 0.0; t = -1; near = -1; nw = 0.0
        if s >= 0:
            Tr = tri.transform[s]; b = Tr[:2].dot(np.array([ix, iy]) - Tr[2]); b0, b1 = float(b[0]), float(b[1]); t = int(s)
            v = TRIS[s]; iz = b0 * LM[v[0], 2] + b1 * LM[v[1], 2] + (1 - b0 - b1) * LM[v[2], 2]
            z = wz(iz) + L * 0.06
        else:
            zs, d = surf_z(ix, iy); near = int(kd.query([ix, iy])[1])
            dd = d * S / PX                                           # world distance from the mesh edge
            if grp == 2: z = 0.25 + L * 0.1; nw = 0.0
            else:
                nw = float(max(0.0, 1 - max(0.0, d * S - 6) / 50.0))
                z = zs - 0.35 * dd * dd + (0.05 if grp == 1 else 0) + L * 0.06
        if grp == 1:
            w = L ** 1.15; col = (0.05 + 0.6 * w, 0.2 + 0.68 * w, 0.28 + 0.66 * w)
        else:
            w = L ** 1.1
            col = (0.85 * w, 0.4 + 0.6 * w, 0.52 + 0.48 * w) if grp == 0 else (0.7 * w, 0.32 + 0.5 * w, 0.42 + 0.42 * w)
            col = tuple(c * (0.25 + 0.75 * w) for c in col)
            if grp == 0 and rng.random() < 0.015: col = (1, .79, .3)
        rows.append([wx(ix), wy(iy), z, *col, grp, t, b0, b1, near, nw])
add(fxs, fys, 0); add(hxs, hys, 1); add(bxs, bys, 2)
arr = np.array(rows, dtype=np.float32)
arr.tofile(os.path.join(JOB, 'particles.bin'))

# landmark positions in world units (z scaled like the particles)
LW = [[round(wx(x), 5), round(wy(y), 5), round(wz(z), 5)] for x, y, z in LM]
json.dump({'stride': 12, 'count': len(arr), 'counts': [int(len(fxs)), int(len(hxs)), int(len(bxs))],
           'lm': LW, 'tris': TRIS.tolist(), 'mouthTri': np.where(mouth_tri)[0].tolist(),
           'chinY': round(wy(chin_y), 4), 'eyeY': round(wy((LM[159, 1] + LM[386, 1]) / 2), 4)},
          open(os.path.join(JOB, 'rig.json'), 'w'))

# ---------- loudness envelope at 48 per second ----------
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(JOB, 'vo.mp3'), '-ac', '1', '-ar', '48000', '-f', 's16le', '-'],
                     capture_output=True, check=True).stdout
a = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768
n = len(a) // 1000
env = np.sqrt((a[:n * 1000].reshape(n, 1000) ** 2).mean(1))
env = np.minimum(1, env / max(1e-6, np.quantile(env, 0.97)))
json.dump([round(float(e), 3) for e in env], open(os.path.join(JOB, 'env48.json'), 'w'))
print(f'particles: face {len(fxs)}, hair {len(hxs)}, body {len(bxs)}; envelope {n} frames; vo {len(a)/48000:.2f}s')
