// 4C House end card + network background for 540x960 code reels.
// Usage (module): import { mountEndCard, drawNetwork } from '/kit/jobs/shared/endcard.js';
//   const ec = mountEndCard({ price: 'from AED 1,000 a month' });  then every frame: ec.render(t - startOfEndCard)
//   drawNetwork(ctx, t, alpha) paints the brand background on a 540x960 canvas.
const cl = v => Math.max(0, Math.min(1, v)), eo = v => 1 - Math.pow(1 - cl(v), 3), ei = v => cl(v) * cl(v);

let s = 11; const R = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
const N = []; for (let i = 0; i < 48; i++) N.push([R() * 540, R() * 1500, 0.6 + R() * 1.6, R() * 6.28]);
const L = []; for (let i = 0; i < N.length; i++) for (let j = i + 1; j < N.length; j++) { const d = Math.hypot(N[i][0] - N[j][0], N[i][1] - N[j][1]); if (d < 150) L.push([i, j, R()]); }

export function drawNetwork(x, t, alpha = 1) {
  x.save(); x.globalAlpha = alpha;
  x.fillStyle = '#0c0b0a'; x.fillRect(0, 0, 540, 960);
  let g = x.createRadialGradient(140, 300 + 20 * Math.sin(t), 0, 140, 300, 380); g.addColorStop(0, 'rgba(0,217,255,.13)'); g.addColorStop(1, 'rgba(0,217,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 540, 960);
  g = x.createRadialGradient(420, 760 - 20 * Math.sin(t * .8), 0, 420, 760, 380); g.addColorStop(0, 'rgba(255,170,80,.11)'); g.addColorStop(1, 'rgba(255,170,80,0)'); x.fillStyle = g; x.fillRect(0, 0, 540, 960);
  x.strokeStyle = 'rgba(0,217,255,.045)'; x.lineWidth = 1;
  for (let i = 0; i <= 540; i += 36) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i, 960); x.stroke(); }
  for (let j = 0; j <= 960; j += 36) { x.beginPath(); x.moveTo(0, j); x.lineTo(540, j); x.stroke(); }
  const oy = t * 14; const P = n => [N[n][0] + 6 * Math.sin(t * .7 + N[n][3]), ((N[n][1] + oy) % 1500 + 1500) % 1500 - 270];
  x.setLineDash([4, 6]); x.strokeStyle = 'rgba(0,217,255,.22)';
  for (const [i, j, ph] of L) {
    const a = P(i), b = P(j); if (Math.abs(a[1] - b[1]) > 200) continue;
    x.beginPath(); x.moveTo(...a); x.lineTo(...b); x.stroke();
    const u = ((t * 0.5 + ph) % 1);
    if (ph < 0.35) { x.setLineDash([]); x.fillStyle = 'rgba(0,217,255,.9)'; x.beginPath(); x.arc(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, 1.8, 0, 7); x.fill(); x.setLineDash([4, 6]); }
  }
  x.setLineDash([]); for (let n = 0; n < N.length; n++) { const p = P(n); x.fillStyle = 'rgba(0,217,255,.75)'; x.beginPath(); x.arc(p[0], p[1], N[n][2], 0, 7); x.fill(); }
  x.restore();
}

const CSS = `
.ec{position:absolute;inset:0;text-align:center;padding:0 40px;pointer-events:none}
.ec .e{opacity:0}
.ec .tile{width:92px;height:92px;margin:200px auto 0;border-radius:20px;background:#00d9ff;color:#0c0b0a;display:grid;place-items:center;font:800 34px M}
.ec .nm{margin-top:22px;font:900 46px M;color:#eaffff;text-shadow:0 0 6px #00d9ff,0 0 18px #00d9ff,0 0 38px rgba(0,217,255,.7)}
.ec .oa{font:700 12px M;letter-spacing:.42em;color:#9fdfe9;margin-top:6px}
.ec .rb{position:relative;margin-top:26px;font:800 32px M}
.ec .rb span{background:linear-gradient(90deg,#ff4d6d,#ff9f1c,#ffd60a,#3ddc84,#00d9ff,#6c63ff,#c86bfa,#ff4d6d);background-size:300% 100%;-webkit-background-clip:text;color:transparent}
.ec .rb .g{position:absolute;left:0;right:0;filter:blur(16px);opacity:.8}
.ec .sub{margin-top:8px;font:500 16px I;color:#f5f5f5}
.ec .pr{margin-top:30px;font:800 24px M;color:#ffc94d}
.ec .btn{display:inline-block;margin-top:14px;padding:16px 34px;border-radius:999px;background:#00d9ff;color:#0c0b0a;font:800 20px M;letter-spacing:.05em}
.ec .f{position:absolute;left:0;right:0;bottom:40px;font:500 12px I;color:#7a7a7a}`;

export function mountEndCard({ price = 'from AED 1,000 a month', line = 'Your content engine.', sub = 'Scroll-stopping creative, every week.', foot = 'Animatic by 4C House · Dubai' } = {}) {
  const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
  const d = document.createElement('div'); d.className = 'ec';
  d.innerHTML = `<div class="e tile">4C</div>
  <div class="e n"><div class="nm">4C House</div><div class="oa">OF ADVERTISING</div></div>
  <div class="e r"><div class="rb"><span class="g">${line}</span><span>${line}</span></div><div class="sub">${sub}</div></div>
  <div class="e b"><div class="pr">${price}</div><div class="btn">4CHOUSE.COM</div></div>
  <div class="e f">${foot}</div>`;
  document.body.appendChild(d);
  const q = c => d.querySelector(c);
  const vis = (el, t0, t) => { const k = eo((t - t0) / 0.45); el.style.opacity = k; el.style.transform = `translateY(${16 * (1 - k)}px)`; };
  return {
    render(t) {
      d.style.display = t < 0 ? 'none' : 'block'; if (t < 0) return;
      const tile = q('.tile'); vis(tile, 0.05, t);
      const pop = eo((t - 0.05) / 0.5); tile.style.transform = `scale(${0.7 + 0.3 * (1 + 2.2 * Math.pow(pop - 1, 3) + 1.2 * Math.pow(pop - 1, 2))})`;
      tile.style.boxShadow = `0 0 ${28 + 12 * Math.sin(t * 3)}px rgba(0,217,255,.65)`;
      vis(q('.n'), 0.35, t); vis(q('.r'), 0.7, t); vis(q('.b'), 1.25, t); vis(q('.f'), 0.2, t);
      d.querySelectorAll('.rb span').forEach(e => e.style.backgroundPosition = `${(t / 8 * 300) % 300}% 0`);
    },
  };
}
