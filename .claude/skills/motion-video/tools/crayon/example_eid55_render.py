# Crayon landmarks v2: wax-on-paper model from claude-drawing-skill (MIT, cloveric) + a moving camera along a mural.
import numpy as np, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from crayon import Crayon
from core import smoothstep, blur

W, H = 1080, 1920; FPS = 24; NS = 8
SAND = '#e6d5b4'
cl = lambda v: max(0.0, min(1.0, v))
ease = lambda v: 1 - (1 - cl(v)) ** 3
eio = lambda v: (lambda u: u * u * (3 - 2 * u))(cl(v))
RED = np.array([200, 16, 46]) / 255; GRN = np.array([0, 132, 61]) / 255
BLK = np.array([34, 30, 28]) / 255; WHT = np.array([250, 248, 242]) / 255

# ---- paper: one sheet of crayon paper, mirrored per slot so the mural has no seams
cache = 'paper2.npz'
if os.path.exists(cache):
    z = np.load(cache); PAPER, TOOTH = z['img'], z['tooth']
else:
    c = Crayon(W, H, seed=55, paper=SAND); c.paper(grain=1.0, fibres=0.5)
    PAPER, TOOTH = c.img.astype(np.float32), c.tooth.astype(np.float32)
    np.savez(cache, img=PAPER, tooth=TOOTH)
def slot_paper(j):
    return (PAPER[:, ::-1] if j % 2 else PAPER).copy(), (TOOTH[:, ::-1] if j % 2 else TOOTH)

# ---- wax deposit (their model): wax lands where tooth + 0 > 1 - contact*pressure
def wax(tooth, contact, pressure=0.95):
    C = np.clip(contact * 1.25, 0, 1) * pressure
    return smoothstep(-0.09, 0.09, tooth - (1 - C)) * smoothstep(0.03, 0.14, C)
def rub(F, tooth, contact, col, x, y, pressure=0.95, opacity=0.95):
    h, w = contact.shape; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    con = contact[y0 - y:y1 - y, x0 - x:x1 - x]
    A = (wax(tooth[y0:y1, x0:x1], con, pressure) * opacity)[..., None]
    U = F[y0:y1, x0:x1]; mix = col * np.clip(U, 0, 1) ** 0.6
    F[y0:y1, x0:x1] = U + (mix - U) * A

# ---- line art (alpha + drawing order) from prep.py
P = {}
for i in range(1, 9):
    z = np.load(f'p{i}.npz'); a_, o_ = z['a'].astype(np.float32), z['o'].astype(np.float32)
    if i == 8:
        sz = (int(a_.shape[1] * 0.74), int(a_.shape[0] * 0.74))
        a_ = np.asarray(Image.fromarray(a_).resize(sz, Image.BILINEAR)); o_ = np.asarray(Image.fromarray(o_).resize(sz, Image.NEAREST))
    a_ = np.clip(blur(a_, 0.8) * 1.4, 0, 1)            # a slightly fatter stick than the pen line
    P[i] = (a_, o_)
COL = {1: RED, 2: GRN, 3: BLK, 4: RED, 5: GRN, 6: BLK, 7: RED, 8: BLK}
def place(i):
    a, _ = P[i]; h, w = a.shape
    return ((W - w) // 2, 925 - h // 2) if i < 8 else (70, 1500 - h)

# ---- the flag, coloured in with their scribble/line on a copy of the last slot's paper
fcache = 'flag2.npz'
PX, PTOP, PBOT, FW, FH = 660, 600, 1500, 330, 165
FX = PX + 8
if os.path.exists(fcache):
    FLAG = np.load(fcache)['img']
else:
    c = Crayon(W, H, seed=56, paper=SAND); c.img = slot_paper(7)[0].copy(); c.tooth = slot_paper(7)[1].copy()
    c.relief = blur(c.tooth, 0.7)
    def box(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    stripes = [(FX, PTOP, FX + FW // 4, PTOP + FH, RED, 80), (FX + FW // 4, PTOP, FX + FW, PTOP + FH // 3, GRN, 8),
               (FX + FW // 4, PTOP + FH // 3, FX + FW, PTOP + 2 * FH // 3, WHT, 8), (FX + FW // 4, PTOP + 2 * FH // 3, FX + FW, PTOP + FH, BLK, 8)]
    for x0, y0, x1, y1, col, ang in stripes:
        before = c.img.copy()
        c.scribble(c.mask(box(x0 + 2, y0 + 2, x1 - 2, y1 - 2)), col, angle=ang, width=16, density=0.9, pressure=0.95, mess=0.05, reach=None)
        if col is WHT:   # white wax barely shows on beige with the glaze model: let it cover like a real white stick
            d = np.clip((c.img - before).mean(-1, keepdims=True), 0, None) * 6
            m = np.zeros((H, W, 1), np.float32); m[y0:y1, x0:x1] = 1
            c.img = np.clip(before + (np.minimum(1, before + d) * 0 + WHT * np.minimum(1, d * 2.5) + before * (1 - np.minimum(1, d * 2.5)) - before) * m, 0, 1)
    c.line(c.poly(box(FX, PTOP, FX + FW, PTOP + FH), amp=1.2), BLK, width=6, closed=True)
    c.line(np.array([(PX, PBOT), (PX + 1, PTOP - 14)], np.float32), BLK, width=11)
    FLAG = c.img.astype(np.float32); np.savez(fcache, img=FLAG)

# ---- intro: four crayon lines that tangle into a scribble (slot 0, screen coordinates)
def lines(F, tooth, t):
    for k, col in enumerate([RED, GRN, WHT, BLK]):
        st = 0.3 + k * 0.25; prog = ease((t - st) / 1.3)
        if prog <= 0: continue
        conv = ease((t - 1.9) / 0.9); fade = 1 - cl((t - 2.7) / 0.5)
        if fade <= 0: continue
        y0 = 880 + k * 55; n = int(W * prog)
        xx = np.arange(0, max(n, 2), 1.0); s_ = xx / W
        ly = y0 + 18 * np.sin(xx / 70 + k * 1.7)
        tx = 540 + 170 * np.cos(2 * np.pi * (5 + k) * s_ + k) + 60 * np.sin(2 * np.pi * (13 + 2 * k) * s_)
        ty = 925 + 170 * np.sin(2 * np.pi * (4 + k) * s_ + k * 0.7) + 60 * np.cos(2 * np.pi * (11 + k) * s_)
        px = xx + (tx - xx) * conv; py = ly + (ty - ly) * conv
        r = 7 if conv < 0.5 else 5
        im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).line(list(zip(px.tolist(), py.tolist())), fill=255, width=2 * r, joint='curve')
        M = blur(np.asarray(im, np.float32) / 255, 1.5)
        rub(F, tooth, M, col, 0, 0, pressure=0.85, opacity=0.95 * fade)

def overlay(F, n, alpha):
    if alpha <= 0: return
    c_, a_ = OV[n]; A = a_ * alpha; F[:] = F * (1 - A) + c_ * A
def ovl(n):
    im = np.asarray(Image.open(f'ov_{n}.png').convert('RGBA'), np.float32) / 255
    return im[..., :3], im[..., 3:]
OV = {n: ovl(n) for n in ['hdr', 'fin1', 'fin2'] + [f'lab{i}' for i in range(1, 8)]}

S = [2.2 + k * 2.25 for k in range(7)]          # landmark k+1 starts drawing at S[k], in slot k
F8 = 17.9                                         # father and son, slot 7
PAN = 0.5                                         # whip-glide between slots

def camera(t):
    """returns (centre x in world px, zoom). Holds on a slot with a slow push while it draws, glides to the next."""
    starts = S + [F8]
    j = 0
    for k in range(8):
        if t >= starts[k] - PAN - 0.05: j = k
    # glide from slot j-1 to j during [starts[j]-PAN-0.05, starts[j]-0.05]
    g0 = starts[j] - PAN - 0.05
    u = eio((t - g0) / PAN) if j > 0 else 1.0
    cx = (j - 1 + u) * W + W / 2 if j > 0 else W / 2
    # slow push while drawing, released during the glide
    local = t - starts[j]
    push = 0.06 * eio(local / 1.9) if local >= 0 else 0.06 * (1 - u) if j > 0 else 0.0
    if j == 7:
        push = 0.08 * eio((t - F8) / 2.4) * (1 - eio((t - 20.4) / 0.45))   # push on the salute, quick pull back for the text
    return cx, 1 + push

def slot_img(j, t):
    F, tooth = slot_paper(j)
    if j == 0 and t < 3.3: lines(F, tooth, t)
    if j < 7:
        k = j + 1; s = S[j]
        if t >= s:
            a, o = P[k]; p = ease((t - s) / 1.5); vis = np.clip((p - o) / 0.012, 0, 1)
            x, y = place(k); rub(F, tooth, a * vis, COL[k], x, y)
    else:
        if t >= 19.2:
            pole = ease((t - 19.2) / 0.6); fp = cl((t - 19.8) / 1.2)
            m = np.zeros((H, W), np.float32)
            ytop = int(PBOT + 20 - (PBOT + 20 - (PTOP - 20)) * pole)
            m[ytop:PBOT + 20, PX - 12:PX + 12] = 1
            if fp > 0: m[PTOP - 12:PTOP + FH + 12, PX + 12:int(FX + FW * fp) + 6] = 1
            F = F + (FLAG - F) * m[..., None]
        if t >= F8:
            a, o = P[8]; p = ease((t - F8) / 1.8); vis = np.clip((p - o) / 0.012, 0, 1)
            x, y = place(8); rub(F, tooth, a * vis, COL[8], x, y)
    return F

def frame(t):
    cx, z = camera(t)
    vw, vh = W / z, H / z
    left = cx - vw / 2; top = 925 - vh * (925 / H)
    j0 = int(np.floor(left / W)); j1 = int(np.floor((left + vw - 1e-3) / W))
    strip = np.concatenate([slot_img(j, t) for j in range(max(0, j0), min(NS - 1, j1) + 1)], 1)
    ox = left - max(0, j0) * W
    im = Image.fromarray((np.clip(strip, 0, 1) * 255).astype(np.uint8))
    im = im.transform((W, H), Image.AFFINE, (vw / W, 0, ox, 0, vh / H, top), resample=Image.BICUBIC)
    Fv = np.asarray(im, np.float32) / 255
    # screen-space type
    overlay(Fv, 'hdr', cl((t - 0.6) / 0.6) * (1 - cl((t - 17.6) / 0.5)))
    for k, s in enumerate(S, 1):
        if s <= t <= s + 2.3:
            overlay(Fv, f'lab{k}', cl((t - s - 0.5) / 0.4) * (1 - cl((t - s - 1.6) / 0.15)))
    if t >= 20.8:
        overlay(Fv, 'fin1', cl((t - 20.8) / 0.6)); overlay(Fv, 'fin2', cl((t - 21.8) / 0.6))
    return Fv

if __name__ == '__main__':
    os.makedirs('fr2', exist_ok=True)
    if sys.argv[1] == 'still':
        ts = [float(v) for v in sys.argv[2].split(',')]
        for t in ts:
            Image.fromarray((np.clip(frame(t), 0, 1) * 255).astype(np.uint8)).save(f'still_{t:05.2f}.jpg', quality=90)
    else:
        a, b = int(sys.argv[1]), int(sys.argv[2])
        for f in range(a, b):
            Image.fromarray((np.clip(frame(f / FPS), 0, 1) * 255).astype(np.uint8)).save(f'fr2/{f:04d}.jpg', quality=90)
