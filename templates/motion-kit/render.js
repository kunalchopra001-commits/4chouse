// Deterministic renderer. The page must set window.__ready = true and window.render(t).
// usage: node render.js <job_dir> <page.html> <out.mp4> [fps]      full render (stops if the shot sheet is not finished)
//        TIMES=1.5,4 node render.js <job_dir> <page.html> <outdir>  stills only
// FROM=3 TO=8 re-renders only that section (seconds).
// WORKERS=3 sets how many browsers share the frames. The job is served at /job/, this folder at /kit/, brand fonts at /fonts/, the shared end card at /tpl/endcard.html.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const { execFileSync } = require('child_process');
const { check } = require('./check.js');
const [jobA, page, out, fpsA] = process.argv.slice(2); const JOB = path.resolve(jobA), KIT = __dirname;
const S = JSON.parse(fs.readFileSync(path.join(JOB, 'shot.json'))); const fps = +(fpsA || S.fps), [W, H] = S.size || [540, 960];
const THREE = path.resolve(path.dirname(require.resolve('three')), '..');
const ROOTS = { kit: KIT, job: JOB, three: THREE, fonts: path.resolve(KIT, '../../assets/fonts'), tpl: path.resolve(KIT, '../particle-face'), site: path.resolve(KIT, '../..') };
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json', '.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg' };
async function open() {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.route('http://local/**', r => {
    const [, root, ...rest] = decodeURIComponent(new URL(r.request().url()).pathname).split('/'); const base = ROOTS[root];
    const f = base && path.join(base, ...rest);
    if (!f || !f.startsWith(base + path.sep) || !fs.existsSync(f)) return r.fulfill({ status: 404, body: 'not found' });
    r.fulfill({ status: 200, body: fs.readFileSync(f), headers: { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' } });
  });
  p.on('console', m => { if (['error', 'warning'].includes(m.type()) && !/GPU stall|favicon/.test(m.text())) console.log('PAGE', m.text().slice(0, 600)); });
  p.on('pageerror', e => { console.log('PAGE EXC', e.message); });
  await p.goto('http://local/job/' + page); await p.waitForFunction(() => window.__ready === true, null, { timeout: 180000 });
  return [b, p];
}
const shot = async (p, t, file) => { await p.evaluate(t => window.render(t), t); await p.screenshot({ path: file }); };
(async () => {
  if (process.env.TIMES) {
    fs.mkdirSync(out, { recursive: true }); const [b, p] = await open();
    for (const t of process.env.TIMES.split(',').map(Number)) { const s = Date.now(); await shot(p, t, `${out}/${t}.png`); console.log(t, Date.now() - s, 'ms'); }
    return b.close();
  }
  const bad = check(path.join(JOB, 'shot.json')); if (bad.length) { console.error('SHOT SHEET NOT READY\n- ' + bad.join('\n- ')); process.exit(1); }
  const dir = out + '.fr'; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
  const n = Math.round(+(process.env.TO || S.duration) * fps), first = Math.round(+(process.env.FROM || 0) * fps); let next = first;
  await Promise.all(Array.from({ length: +(process.env.WORKERS || 3) }, async () => {
    const [b, p] = await open();
    while (next < n) { const f = next++; await shot(p, f / fps, `${dir}/${String(f - first).padStart(5, '0')}.png`); if (f % 48 === 0) console.log(`${f}/${n}`); }
    await b.close();
  }));
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-framerate', String(fps), '-i', dir + '/%05d.png', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out]);
  fs.rmSync(dir, { recursive: true, force: true }); console.log('done', out);
})().catch(e => { console.error(e); process.exit(1); });
