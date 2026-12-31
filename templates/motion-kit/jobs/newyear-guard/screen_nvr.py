# Laptop NVR screen (960x600, 1+5 layout): big main view switching CAM 01-03 with a tracking box on UNIT 04,
# five small cameras (four zones + one dead feed) that flip to red-eyed staring robots in a cascade at the turn.
import sys, json, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
D, OUT, CFG = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3]))
W, H, FPS, MW, MH, SW, SH = 960, 600, 24, 640, 400, 320, 200
FI = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
f14, f11, f10, f18 = (ImageFont.truetype(FI, s) for s in (14, 11, 10, 18))
rng = np.random.default_rng(3)
def clipframes(f, a, b, rev):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(b - a), '-i', f'{D}/{f}', '-vf', f'fps={FPS},scale=711:{MH},crop={MW}:{MH}',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    n = len(raw) // (MW * MH * 3); a = np.frombuffer(raw[:n * MW * MH * 3], np.uint8).reshape(n, MH, MW, 3)
    return a[::-1] if rev else a
def still(f):
    im = cv2.imread(f'{D}/{f}')[:, :, ::-1]; h, w = im.shape[:2]; s = SH / h; im = cv2.resize(im, (round(w * s), SH), interpolation=cv2.INTER_AREA)
    x = (im.shape[1] - SW) // 2; return im[:, x:x + SW]
def grade(f, hh, ww):
    f = f.astype(np.float32) / 255; r, g, b = f[..., 0], f[..., 1], f[..., 2]
    y = .3 * r + .59 * g + .11 * b; red = np.clip((r - np.maximum(g, b) - .09) / .2, 0, 1)
    k = (.85 * (1 - red))[..., None]; yc = np.clip((y - .5) * 1.25 + .5, 0, 1)
    o = f * (yc / np.maximum(y, 1e-3))[..., None] * (1 - k) + np.stack([yc * .94, yc * 1.04, yc * .92], -1) * k
    o += rng.normal(0, .035, (hh // 2, ww // 2)).astype(np.float32).repeat(2, 0).repeat(2, 1)[..., None]
    o *= np.where((np.arange(hh) % 3) == 0, .9, 1.0).astype(np.float32)[:, None, None]
    return np.clip(o, 0, 1)
SM = [(still(n), still(r)) for n, r in CFG['zones']]
SMP = [(640, 0), (640, 200), (640, 400), (0, 400), (320, 400)]
SML = CFG['zone_labels']
def lerpbox(bx, p): a, b = np.float32(bx[0]), np.float32(bx[1]); return a + (b - a) * p
w = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
T_TURN, TB, TE = CFG['turn'], *CFG['nosig']
def frame(t, main, lab, box, alert):
    can = np.zeros((H, W, 3), np.float32) + .06
    if main is not None: can[:MH, :MW] = grade(main, MH, MW)
    for i, ((n, r), (x, y)) in enumerate(zip(SM, SMP)):
        if i == 4: continue
        ti = T_TURN + .22 * i
        if abs(t - ti) < 1.5 / FPS: c = rng.random((SH, SW, 1)).astype(np.float32).repeat(3, 2) * .8
        else: c = grade(r if t >= ti else n, SH, SW) * (1 + .03 * np.sin(t * 7 + i))
        can[y:y + SH, x:x + SW] = c
    can[400:600, 320:640] = .02 + rng.random((SH, SW, 1)).astype(np.float32) * .05
    im = Image.fromarray((np.clip(can, 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im); c = (235, 240, 235)
    for x in (640,): d.line((x, 0, x, H), fill=(30, 30, 30), width=3)
    for y in (200, 400): d.line((640, y, W, y), fill=(30, 30, 30), width=3)
    d.line((0, 400, 640, 400), fill=(30, 30, 30), width=3); d.line((320, 400, 320, H), fill=(30, 30, 30), width=3)
    if main is not None:
        d.rectangle((1, 1, MW - 2, MH - 2), outline=(90, 200, 110), width=2)
        d.text((14, 12), lab, font=f14, fill=c); d.text((MW - 14, 12), f'31-12-2026  23:59:{min(59, int(30 + t)):02d}', font=f14, fill=c, anchor='ra')
        d.text((14, 32), 'AI-GENERATED FOOTAGE · 4C HOUSE', font=f10, fill=(200, 205, 200))
        if int(t * 1.5) % 2 == 0: d.ellipse((14, MH - 30, 26, MH - 18), fill=(255, 43, 43))
        d.text((32, MH - 32), 'REC', font=f14, fill=c)
        if box is not None:
            x0, y0, x1, y1 = [float(v) for v in box]; col = (255, 60, 50) if alert else (90, 255, 110); L = 14
            for (px, py, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
                d.line((px, py, px + sx * L, py), fill=col, width=2); d.line((px, py, px, py + sy * L), fill=col, width=2)
            tag = 'ALERT · UNIT 04' if alert else 'MOTION · UNIT 04'
            ty = y0 - 16 if y0 > 50 else y0 + 4
            d.rectangle((x0 + (0 if y0 > 50 else 4), ty, x0 + (0 if y0 > 50 else 4) + d.textlength(tag, font=f11) + 8, ty + 14), fill=col); d.text((x0 + (4 if y0 > 50 else 8), ty + 1), tag, font=f11, fill=(0, 0, 0))
    else:
        if t >= TB + .3:
            a = 217 if int(t * 2) % 2 else 140; d.text((MW / 2, MH / 2), 'NO SIGNAL', font=f18, fill=(a, a, a), anchor='mm'); d.text((MW / 2, MH / 2 + 22), 'CAM 01', font=f11, fill=(a, a, a), anchor='mm')
    for i, (x, y) in enumerate(SMP):
        d.text((x + 8, y + 7), SML[i], font=f10, fill=c)
    d.text((480, 500), 'NO SIGNAL', font=f11, fill=(170, 170, 170), anchor='mm')
    if t >= TB:  # every feed drops at the blackout
        im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
        if t >= TB + .3:
            a = 217 if int(t * 2) % 2 else 140; d.text((W / 2, H / 2), 'NO SIGNAL', font=f18, fill=(a, a, a), anchor='mm'); d.text((W / 2, H / 2 + 24), 'ALL CAMERAS', font=f11, fill=(a, a, a), anchor='mm')
    return np.asarray(im)
t = 0.0
for cut in CFG['cuts']:
    fr = clipframes(cut['f'], cut['a'], cut['b'], cut.get('rev', False)); n = len(fr)
    for i, m in enumerate(fr):
        p = i / max(1, n - 1); box = lerpbox(cut['box'], p) if cut.get('box') else None
        alert = t >= cut.get('alert', 1e9)
        w.stdin.write(frame(t, m, cut['lab'], box, alert).tobytes()); t += 1 / FPS
while t < TE: w.stdin.write(frame(t, None, '', None, False).tobytes()); t += 1 / FPS
w.stdin.close(); w.wait(); print('screen to', round(t, 2))
