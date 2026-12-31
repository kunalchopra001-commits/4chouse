# Build the laptop's CCTV feed (960x600) from Higgsfield clips: cut list, CCTV grade that keeps reds, overlays, NO SIGNAL.
import sys, json, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1], sys.argv[2]
cfg = json.load(open(sys.argv[3]))  # {"cuts":[[file,in,out,zoom_label],...], "nosig":[t_black,t_end]}
W, H, FPS = 960, 600, 24
def frames(f, a, b):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(b - a), '-i', f'{D}/{f}', '-vf', f'fps={FPS},scale=1067:600,crop={W}:{H}',
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    n = len(p) // (W * H * 3); return np.frombuffer(p[:n * W * H * 3], np.uint8).reshape(n, H, W, 3)
FI = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
f15, f11, f18 = ImageFont.truetype(FI, 15), ImageFont.truetype(FI, 11), ImageFont.truetype(FI, 18)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
vig = np.clip(1 - .55 * np.clip((np.hypot(xx - W / 2, yy - H / 2) - H * .27) / (H * .38), 0, 1), 0, 1)[..., None]
lines = np.where((np.arange(H) % 3) == 0, .9, 1.0).astype(np.float32)[:, None, None]
rng = np.random.default_rng(3)
def grade(fr):
    f = fr.astype(np.float32) / 255; r, g, b = f[..., 0], f[..., 1], f[..., 2]
    y = .3 * r + .59 * g + .11 * b; red = np.clip((r - np.maximum(g, b) - .09) / .2, 0, 1)
    k = (.85 * (1 - red))[..., None]; yc = np.clip((y - .5) * 1.25 + .5, 0, 1)
    sc = (yc / np.maximum(y, 1e-3))[..., None]; grey = np.stack([yc * .94, yc * 1.04, yc * .92], -1)
    o = f * sc * (1 - k) + grey * k
    o += rng.normal(0, .035, (H // 2, W // 2)).astype(np.float32).repeat(2, 0).repeat(2, 1)[..., None]
    return np.clip(o * lines * vig, 0, 1)
def overlay(img, t, label):
    im = Image.fromarray((img * 255).astype(np.uint8)); d = ImageDraw.Draw(im); c = (235, 240, 235)
    d.text((26, 34), 'CAM 04  ·  WAREHOUSE B', font=f15, fill=c)
    d.text((W - 26, 34), f'31-12-2026  23:59:{min(59, int(30 + t)):02d}', font=f15, fill=c, anchor='ra')
    d.text((26, 56), 'AI-GENERATED FOOTAGE · 4C HOUSE', font=f11, fill=(200, 205, 200))
    if int(t * 1.5) % 2 == 0: d.ellipse((25, H - 51, 39, H - 37), fill=(255, 43, 43))
    d.text((46, H - 52), 'REC', font=f15, fill=c); d.text((W - 26, H - 52), label, font=f15, fill=c, anchor='ra')
    return np.asarray(im)
w = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
t = 0.0
for f, a, b, lab in cfg['cuts']:
    for fr in frames(f, a, b):
        w.stdin.write(overlay(grade(fr), t, lab).tobytes()); t += 1 / FPS
tb, te = cfg['nosig']
while t < te:
    im = Image.new('RGB', (W, H), (0, 0, 0))
    if t >= tb + .3:
        d = ImageDraw.Draw(im); a = 217 if int(t * 2) % 2 else 140
        d.text((W / 2, H / 2), 'NO SIGNAL', font=f18, fill=(a, a, a), anchor='mm'); d.text((W / 2, H / 2 + 24), 'CAM 04', font=f11, fill=(a, a, a), anchor='mm')
    w.stdin.write(np.asarray(im).tobytes()); t += 1 / FPS
w.stdin.close(); w.wait(); print('screen frames to', round(t, 2))
