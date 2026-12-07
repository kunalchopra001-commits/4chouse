// usage: node render.js <job_dir> <page> <out.mp4> <seconds> [fps]
//        TIMES=1.5,4.2 node render.js <job_dir> <page> <outprefix>   (stills only, for checking)
// Serves this template folder at /tpl/ and the job folder at /job/ (in-process, no web server) and renders window.render(t).
// Needs playwright and three (npm install in this folder, or set THREE_JS to a three.module.js path).
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path'); const { execSync } = require('child_process');
const TPL = __dirname;
const [jobA, page, out, dur, fpsA] = process.argv.slice(2); const JOB = path.resolve(jobA); const fps = +(fpsA || 24);
let THREE_JS = process.env.THREE_JS; if (!THREE_JS) { try { THREE_JS = require.resolve('three/build/three.module.js', { paths: [TPL, process.cwd()] }); } catch (e) { console.error('three not found: run npm install in', TPL, 'or set THREE_JS'); process.exit(1); } }
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.bin': 'application/octet-stream' };
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 540, height: 960 } });
  await p.route('http://local/**', r => {
    const u = new URL(r.request().url()); const rel = decodeURIComponent(u.pathname); let f = null;
    if (rel === '/tpl/three.module.js') f = THREE_JS;
    else if (rel.startsWith('/tpl/')) { f = path.join(TPL, rel.slice(5)); if (!f.startsWith(TPL)) f = null; }
    else if (rel.startsWith('/job/')) { f = path.join(JOB, rel.slice(5)); if (!f.startsWith(JOB)) f = null; }
    if (!f || !fs.existsSync(f)) return r.fulfill({ status: 404, body: 'nf' });
    r.fulfill({ status: 200, body: fs.readFileSync(f), headers: { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' } });
  });
  p.on('console', m => { if (m.type() === 'error') console.log('PAGE ERR', m.text()); });
  p.on('pageerror', e => console.log('PAGE EXC', e.message));
  await p.goto('http://local/tpl/' + page);
  await p.waitForFunction(() => window.__ready === true, null, { timeout: 120000 });
  if (process.env.TIMES) {
    fs.mkdirSync(out, { recursive: true });
    for (const t of process.env.TIMES.split(',').map(Number)) { await p.evaluate(t => window.render(t), t); await p.screenshot({ path: `${out}/${t}.png` }); }
    await b.close(); console.log('stills', out); return;
  }
  const dir = out + '.fr'; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir);
  const n = Math.round(+dur * fps);
  for (let f = 0; f < n; f++) { await p.evaluate(t => window.render(t), f / fps); await p.screenshot({ path: `${dir}/${String(f).padStart(4, '0')}.png` }); if (f % 48 === 0) process.stdout.write(`\r${f}/${n}`); }
  await b.close();
  execSync(`ffmpeg -v error -y -framerate ${fps} -i ${dir}/%04d.png -c:v libx264 -crf 17 -pix_fmt yuv420p -movflags +faststart ${out}`);
  fs.rmSync(dir, { recursive: true, force: true });
  console.log('\ndone', out, n);
})();
