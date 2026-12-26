// The six motion terms as plain functions. No dependencies: works for 2D (HTML, canvas, GSAP pages) and 3D.
// Everything depends only on time, so any frame can be rendered in any order.
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, k) => a + (b - a) * k;
export const prog = (t, start, dur) => clamp((t - start) / dur);

// EASING: nothing moves at one flat speed.
export const ease = {
  linear: x => x,
  out: x => x >= 1 ? 1 : 1 - Math.pow(2, -10 * x),                         // brand default: quick start, soft landing
  smooth: x => x < .5 ? 4 * x ** 3 : 1 - Math.pow(-2 * x + 2, 3) / 2,      // camera moves
  in: x => x ** 3,                                                          // leaving the frame
};
// OVERSHOOT: goes a little too far, then settles. amount 1 = subtle, 1.7 = normal, 3 = cartoon.
export const overshoot = (x, amount = 1.7) => 1 + (amount + 1) * (x - 1) ** 3 + amount * (x - 1) ** 2;

// FOLLOW-THROUGH: loose parts keep swinging after the main thing stops.
// path = position of the main object on every frame; returns a swing angle (radians) for every frame.
export function followThrough(path, fps, { length = .5, damping = 1.6, gain = .35 } = {}) {
  const sub = 8, dt = 1 / fps / sub, out = []; let a = 0, v = 0;
  const at = i => path[clamp(i, 0, path.length - 1)];
  for (let i = 0; i < path.length; i++) {
    out.push(a); const acc = (at(i + 1) - 2 * at(i) + at(i - 1)) * fps * fps;
    for (let s = 0; s < sub; s++) { v += (-(9.81 / length) * Math.sin(a) - damping * v - gain * acc / length * Math.cos(a)) * dt; a += v * dt; }
  }
  return out;
}
export const sample = (arr, f) => { const i = clamp(Math.floor(f), 0, arr.length - 1), j = Math.min(i + 1, arr.length - 1); return lerp(arr[i], arr[j], clamp(f - i)); };

// PARALLAX for flat layers: near layers slide more than far ones. depth 1 = subject, 4 = far away, .5 = foreground.
// (In 3D it happens by itself as long as the camera MOVES sideways instead of only turning.)
export const parallax = (cameraX, depth) => -cameraX / depth;

// WHIP PAN: slow, very fast, slow. Swap the scene at the midpoint, when the blur hides it.
export const whip = (t, start, dur = .5) => { const x = prog(t, start, dur); return x < .5 ? 16 * x ** 5 : 1 - Math.pow(-2 * x + 2, 5) / 2; };

// MOTION BLUR: average several moments inside one frame, like a real camera shutter (180 degrees = half the frame).
// draw(time) must draw to `source`; the blurred result lands in ctx.
export function motionBlur(ctx, source, draw, t, { fps = 24, shutter = .5, samples = 8 } = {}) {
  ctx.save();
  for (let i = 0; i < samples; i++) { draw(t + (samples > 1 ? (i / (samples - 1) - .5) : 0) * shutter / fps); ctx.globalAlpha = 1 / (i + 1); ctx.drawImage(source, 0, 0, ctx.canvas.width, ctx.canvas.height); }
  ctx.restore();
}
