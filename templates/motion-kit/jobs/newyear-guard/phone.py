# Phone-filmed laptop composite: desk still (green screen) + landscape CCTV film, smooth handheld drift, focus, moire, glare.
import sys, json, subprocess, numpy as np, cv2, math
D = sys.argv[1]; OUT = sys.argv[2]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 725
FPS, OW, OH = 24, 540, 960
desk = cv2.imread(f'{D}/desk.png')[:, :, ::-1].astype(np.float32) / 255
desk = cv2.resize(desk, (765, 1360), interpolation=cv2.INTER_AREA)
c = json.load(open(f'{D}/corners.json')); Q = np.float32([c[k] for k in ['TL', 'TR', 'BR', 'BL']]) / 2
# green matte with soft edge + despill
r, g, b = desk[..., 0], desk[..., 1], desk[..., 2]
gs = g - np.maximum(r, b)
quad = np.zeros(desk.shape[:2], np.float32); cv2.fillConvexPoly(quad, (Q * 16).astype(np.int32), 1.0, lineType=cv2.LINE_AA, shift=4)
alpha = np.clip((gs - .08) / .18, 0, 1) * np.clip(cv2.GaussianBlur(quad, (0, 0), 3) * 1.6, 0, 1)
alpha = cv2.GaussianBlur(alpha, (0, 0), .6)
desk[..., 1] = np.where(gs > 0, np.minimum(g, np.maximum(r, b) + .02), g)
glowm = cv2.GaussianBlur(quad, (0, 0), 90) * (1 - alpha); glowm /= glowm.max()
glowm = glowm[..., None]
SW, SH = 960, 600
Hs = cv2.getPerspectiveTransform(np.float32([[0, 0], [SW, 0], [SW, SH], [0, SH]]), Q)
# moire: two slightly mismatched gratings in screen space -> slow curved beat bands
yy, xx = np.mgrid[0:SH, 0:SW].astype(np.float32)
def ss(a, b, x):
    x = min(1, max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
# camera keyframes: (t, crop width, cx, cy) in half-res desk px
K = [(0, 700, 392, 640), (3.0, 700, 392, 630), (5.6, 640, 395, 600), (9.0, 630, 395, 595), (11.5, 592, 401, 580),
     (12.3, 592, 401, 580), (15.0, 690, 390, 640), (16.4, 690, 390, 640), (19.2, 630, 398, 592), (21.6, 585, 401, 578),
     (24.4, 585, 401, 578), (26.4, 650, 397, 605), (28.2, 650, 397, 605), (30.2, 620, 398, 598)]
def cam(t):
    for i in range(len(K) - 1):
        a, bb = K[i], K[i + 1]
        if t <= bb[0]:
            p = ss(a[0], bb[0], t); return [a[j] + (bb[j] - a[j]) * p for j in (1, 2, 3)]
    return list(K[-1][1:])
import os
_E = json.load(open(os.environ['CAMK'])) if os.environ.get('CAMK') else {}
if 'K' in _E: K = [tuple(k) for k in _E['K']]
FOC = _E.get('focus', [10.0, 20.3]); BLK = _E.get('black', 28.3)
LABEL = _E.get('label', 'Staged scene · AI voices · code-built CCTV film · 4C House')
def S(t, f, ph): return math.sin(2 * math.pi * f * t + ph)
rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'{D}/screen.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OW}x{OH}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
from PIL import Image, ImageDraw, ImageFont
_li = Image.new('RGBA', (OW, 40), (0, 0, 0, 0)); _d = ImageDraw.Draw(_li)
_d.text((OW / 2, 20), LABEL, font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf', 12), fill=(235, 235, 235, 150), anchor='mm')
LAB = np.asarray(_li).astype(np.float32) / 255
_fs = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 26)
SUBS = []
for a, b, txt in _E.get('subs', []):
    si = Image.new('RGBA', (OW, 90), (0, 0, 0, 0)); sd = ImageDraw.Draw(si)
    sd.text((OW / 2, 45), txt, font=_fs, fill=(255, 214, 0, 255), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0, 255))
    SUBS.append((a, b, np.asarray(si).astype(np.float32) / 255))
rng = np.random.default_rng(7); last = None
for n in range(N):
    t = n / FPS + float(__import__("os").environ.get("T0", 0))
    buf = rd.stdout.read(SW * SH * 3)
    if len(buf) == SW * SH * 3: last = np.frombuffer(buf, np.uint8).reshape(SH, SW, 3).astype(np.float32) / 255
    scr = last.copy()
    # screen look: emissive lift, cool white, viewing-angle falloff to lower right
    scr = np.power(np.clip(scr, 0, 1), .88) * 1.12 * np.float32([.97, 1.0, 1.05])
    scr *= (1 - .18 * (xx / SW * .6 + yy / SH * .4))[..., None]
    ph = .35 * t + .9 * S(t, .11, 1)
    moi = .035 * np.cos(2 * np.pi * (xx * .021 + yy * .013 + (xx - 480) ** 2 * 1.2e-5) + ph)
    scr = scr * (1 + np.stack([moi, np.roll(moi, 3, 1), np.roll(moi, 6, 1)], -1))
    scr = cv2.GaussianBlur(scr, (0, 0), .7)
    smean = scr.reshape(-1, 3).mean(0)
    # camera
    w, cx, cy = cam(t)
    cx += 5 * S(t, .11, 1) + 3 * S(t, .23, 2) + 1.2 * S(t, .41, .5)
    cy += 6 * S(t, .09, 3) + 2.5 * S(t, .27, 1) + 1.0 * S(t, .47, 2)
    rot = .35 * S(t, .08, .3) + .15 * S(t, .21, 1.7)
    h = w * 16 / 9; cx = min(max(cx, w / 2 + 2), 765 - w / 2 - 2); cy = min(max(cy, h / 2 + 2), 1360 - h / 2 - 2)
    sc = OW / w
    A = cv2.getRotationMatrix2D((cx, cy), rot, sc); A[0, 2] += OW / 2 - cx; A[1, 2] += OH / 2 - cy
    A3 = np.vstack([A, [0, 0, 1]])
    base = cv2.warpAffine(desk, A, (OW, OH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    al = cv2.warpAffine(alpha, A, (OW, OH), flags=cv2.INTER_LINEAR)[..., None]
    gl = cv2.warpAffine(glowm, A, (OW, OH), flags=cv2.INTER_LINEAR)[..., None]
    sw = cv2.warpPerspective(scr, A3 @ Hs, (OW, OH), flags=cv2.INTER_AREA if sc < .9 else cv2.INTER_LINEAR)
    # screen light on the desk follows the picture (red eyes tint the keyboard, black dims the room)
    base = base * (1 + gl * (smean / .16 - 1) * .35) + gl * smean * .25
    # glare: lamp reflection, moves slightly against the camera drift
    gx = (Q[0, 0] + 120 - (cx - 392) * .6); gy = (Q[0, 1] + 90 - (cy - 600) * .6)
    gpt = A @ np.float32([gx, gy, 1])
    Y, X = np.ogrid[0:OH, 0:OW]
    glare = np.exp(-(((X - gpt[0]) * .8 + (Y - gpt[1]) * .45) ** 2 / (2 * 70 ** 2) + ((X - gpt[0]) * -.45 + (Y - gpt[1]) * .8) ** 2 / (2 * 150 ** 2))).astype(np.float32)
    sw = 1 - (1 - sw) * (1 - .07 * glare[..., None])
    f = base * (1 - al) + sw * al
    # auto exposure: when the screen goes dark the phone lifts gain (and noise)
    gain = 1 + .2 * ss(BLK, BLK + 1.3, t)
    f *= gain
    # focus: hunt at the start, small breath on each push in
    sig = 2.6 * (1 - ss(0, .7, t)) + .9 * math.exp(-((t - .95) / .12) ** 2) + sum(.65 * math.exp(-((t - tf) / .25) ** 2) for tf in FOC)
    if sig > .15: f = cv2.GaussianBlur(f, (0, 0), sig)
    else: f = np.clip(f + (f - cv2.GaussianBlur(f, (0, 0), 1.2)) * .35, 0, 1)
    nz = rng.normal(0, .012 * gain, (OH // 2, OW // 2)).astype(np.float32)
    f = f + cv2.resize(nz, (OW, OH))[..., None]
    f = np.clip(f, 0, 1); f[OH - 52:OH - 12] = f[OH - 52:OH - 12] * (1 - LAB[..., 3:]) + LAB[..., :3] * LAB[..., 3:]
    for a, b, si in SUBS:
        if a <= t < b:
            op = min(1, (t - a) / .08, (b - t) / .08); al_ = si[..., 3:] * op; y0 = OH - 200
            f[y0:y0 + 90] = f[y0:y0 + 90] * (1 - al_) + si[..., :3] * al_
    out = (f * 255 + .5).astype(np.uint8)
    wr.stdin.write(out.tobytes())
    if n % 120 == 0: print(n, flush=True)
wr.stdin.close(); wr.wait(); rd.kill()
