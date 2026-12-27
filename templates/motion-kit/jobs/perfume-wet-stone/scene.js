// Perfume bottle on wet slate. 1 unit = 10 cm. Positions come from shot.json / blocking.json.
import { createStage, maps, rng } from '/kit/lib/look.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

// smooth, tileable noise (seeded)
function noise(seed, n = 64) { const r = rng(seed), g = Float32Array.from({ length: n * n }, r), f = x => x * x * (3 - 2 * x), at = (x, y, wx, wy) => g[((y % wy) + wy) % wy * n + ((x % wx) + wx) % wx];
  return (x, y, wx = n, wy = n) => { const i = Math.floor(x), j = Math.floor(y), a = f(x - i), b = f(y - j); return (at(i, j, wx, wy) * (1 - a) + at(i + 1, j, wx, wy) * a) * (1 - b) + (at(i, j + 1, wx, wy) * (1 - a) + at(i + 1, j + 1, wx, wy) * a) * b; }; }
const slate = (seed, dry = 38) => maps(512, (c, h, g, S) => {
  const N = noise(seed), M = noise(seed + 9), im = [c, h, g].map(x => x.createImageData(S, S));
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
    let v = 0; for (const [f, a] of [[4, .5], [8, .25], [16, .13], [32, .12]]) v += N(x / S * f, y / S * f * 2, f, f * 2) * a;
    const ledge = Math.floor(v * 9) / 9, hgt = ledge * .65 + v * .35, wet = M(x / S * 8, y / S * 8, 8, 8) * .6 + M(x / S * 16, y / S * 16, 16, 16) * .4, i = (y * S + x) * 4, k = .55 + hgt * .7;
    const put = (d, ...p) => { d.data[i] = p[0]; d.data[i + 1] = p[1]; d.data[i + 2] = p[2]; d.data[i + 3] = 255; };
    put(im[0], 62 * k, 66 * k, 70 * k); put(im[1], hgt * 255, hgt * 255, hgt * 255); const r = dry + 170 * Math.max(0, wet * .55 + hgt * .75 - .5); put(im[2], r, r, r);
  }
  [c, h, g].forEach((x, i) => x.putImageData(im[i], 0, 0));
}, 5);

// still water: broad soft ripples, no grain
const water = seed => maps(512, (c, h, g, S) => { const N = noise(seed, 8), N2 = noise(seed + 1, 16), im = h.createImageData(S, S);
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) { const v = (N(x / S * 8, y / S * 8) * .7 + N2(x / S * 16, y / S * 16) * .3) * 255, i = (y * S + x) * 4; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; }
  h.putImageData(im, 0, 0); c.fillStyle = '#0b0e11'; c.fillRect(0, 0, S, S); g.fillStyle = '#161616'; g.fillRect(0, 0, S, S); }, 2.5);

export function build(w, h, shot) {
  const st = createStage(w, h, { ground: '#20160f', exposure: 1.05 }), { THREE, scene, surface } = st, B = Object.fromEntries(shot.blocks.map(b => [b.name, b]));
  const add = (g, m, x, y, z, p = scene, cast = true) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.castShadow = cast; o.receiveShadow = true; p.add(o); return o; };
  Object.assign(st.opt, { night: .97, keyPower: 95, bloom: .16, glowPower: 1, aperture: .012 });
  // sunset sky: painted gradient, warm at the horizon on the sun side
  const c = document.createElement('canvas'); c.width = 256; c.height = 512; const g = c.getContext('2d'); let gr = g.createLinearGradient(0, 0, 0, 512); [[0, '#10151d'], [.3, '#2a2c33'], [.5, '#8a5636'], [.6, '#d98a48'], [.66, '#5a3a28'], [1, '#17120f']].forEach(a => gr.addColorStop(...a)); g.fillStyle = gr; g.fillRect(0, 0, 256, 512);
  gr = g.createRadialGradient(80, 285, 4, 80, 285, 130); gr.addColorStop(0, 'rgba(255,214,150,.95)'); gr.addColorStop(.25, 'rgba(255,170,90,.5)'); gr.addColorStop(1, 'rgba(255,150,70,0)'); g.fillStyle = gr; g.fillRect(0, 0, 256, 512);
  const sky = new THREE.CanvasTexture(c); sky.colorSpace = THREE.SRGBColorSpace; const back = new THREE.Mesh(new THREE.PlaneGeometry(26, 30), new THREE.MeshBasicMaterial({ map: sky })); back.position.set(0, 1.6, -13); scene.add(back);
  const k = shot.key_light; st.key.position.set(...k.at); st.key.target.position.set(...k.look); st.key.color.set('#ffc07a');
  // soft light from the front so the label and stone stay readable
  const soft = new THREE.PointLight('#b9cbe0', 5, 9, 1.6); soft.position.set(1.8, 2.6, 3.2); scene.add(soft);
  const rim = new THREE.PointLight('#ffb066', 6, 6, 1.6); rim.position.set(1.7, 1.6, -1.6); scene.add(rim);
  const S1 = slate(5), S2 = slate(5, 92); const pool = st.wetFloor({ size: 40, set: water(8), repeat: [9, 9], roughness: .2 });
  // rough stones: subdivided boxes pushed about by noise
  const rock = (b, seed, rep, amp, flat) => { const [x, y, z] = b.size, geo = new RoundedBoxGeometry(x, y, z, 14, Math.min(x, y, z) * .16), P = geo.attributes.position, N = noise(seed), N2 = noise(seed + 3);
    for (let i = 0; i < P.count; i++) { const a = P.getX(i), d = P.getY(i), e = P.getZ(i), q = (N(a * 3 + 9, e * 3 + d * 5 + 9) - .5) * amp + (N2(a * 8 + 9, e * 8 + d * 11 + 9) - .5) * amp * .4, top = flat && d > y / 2 - .02 ? .12 : 1; if (flat && Math.abs(geo.attributes.normal.getZ(i)) > .7) geo.attributes.uv.setXY(i, a / x + .5, d / z + .5);   // stone texture keeps its scale on the thin front face
      P.setXYZ(i, a * (1 + q * top), d + (top < 1 ? 0 : q * y * .3), e * (1 + q * top)); }
    geo.computeVertexNormals(); return add(geo, surface({ set: S1, repeat: rep, roughness: .5 }), b.at[0], b.at[1] + y / 2, b.at[2]); };
  rock(B.slab, 21, [1.6, 1.1], .1, true); // boulders and cliffs: a dense ball pushed out towards a box, then broken into ledges
  const boulder = (b, seed, rep) => { const [x, y, z] = b.size, geo = new THREE.SphereGeometry(1, 160, 110), P = geo.attributes.position, N = noise(seed), v = new THREE.Vector3();
    const n3 = (q, f) => (N(q.x * f + 20, q.y * f + 20) + N(q.y * f + 31, q.z * f + 27) + N(q.z * f + 43, q.x * f + 37)) / 3;
    for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i); const box = 1 / Math.max(Math.abs(v.x), Math.abs(v.y), Math.abs(v.z)); let q = n3(v, 1.7) * .9 + n3(v, 4) * .3 + n3(v, 11) * .06; const qs = q * 9, qf = qs - Math.floor(qs); q = q * .55 + (Math.floor(qs) + qf ** 4 * (5 - 4 * qf)) / 9 * .45; v.multiplyScalar((1 + (box - 1) * .5) * (.45 + q * .85)); P.setXYZ(i, v.x * x * .58, v.y * y * .62, v.z * z * .58); }
    geo.computeVertexNormals(); return add(geo, surface({ set: S2, repeat: rep, roughness: .5 }), b.at[0], b.at[1] + y * .42, b.at[2]); };
  boulder(B.rock_near_left, 31, [2, 1]); boulder(B.rock_near_right, 41, [2, 1]); boulder(B.cliff_left, 51, [4, 3]); boulder(B.cliff_right, 66, [4, 3]);
  // bottle: thick clear glass, amber perfume inside
  const [bw, bh, bd] = B.bottle.size, by = B.bottle.at[1], bottle = new THREE.Group(); bottle.position.set(0, by, 0); scene.add(bottle);
  const env = scene.environment, glass = new THREE.MeshPhysicalMaterial({ color: '#fff', roughness: .02, transmission: 1, thickness: .22, ior: 1.48, attenuationColor: new THREE.Color('#ffe2b8'), attenuationDistance: 2.5, specularIntensity: 1, envMap: env, envMapIntensity: .55, clearcoat: 1, clearcoatRoughness: .02 });
  add(new RoundedBoxGeometry(bw, bh, bd, 8, .07), glass, 0, bh / 2, 0, bottle, false);
  const lh = bh * .74, lg = new RoundedBoxGeometry(bw - .1, lh + .16, bd - .1, 6, .045), juice = new THREE.ShaderMaterial({ uniforms: { sun: { value: 1 }, h: { value: lh } },
    vertexShader: 'varying vec3 p, n, v; void main(){ p = position; n = normalMatrix * normal; vec4 q = modelViewMatrix * vec4(position, 1.); v = -q.xyz; gl_Position = projectionMatrix * q; }',
    // the sun enters from behind left and fades as it crosses the liquid; bottom and edges are deeper
    fragmentShader: 'uniform float sun, h; varying vec3 p, n, v; void main(){ float y = p.y / h + .5, x = p.x / .71 + .5; float thru = exp(-2.3 * x) * (.3 + .8 * y) + .12 * smoothstep(.75, 1., x); float f = pow(1. - abs(dot(normalize(n), normalize(v))), 2.); vec3 deep = vec3(.22, .045, .006), lit = vec3(1.15, .4, .055); vec3 c = mix(deep, lit, clamp(thru * sun, 0., 1.)); c *= .72 + .28 * smoothstep(0., .5, y); c += lit * .55 * exp(-pow((x - .16 - .05 * y) * 13., 2.)) * sun * (.3 + .7 * y); c += lit * .35 * smoothstep(.02, 0., abs(y - .985)) * sun; if (y > .998) c = mix(vec3(.5, .17, .03), vec3(1.25, .62, .2), smoothstep(.9, .1, x)) * (.55 + .45 * sun); if (n.z > .2 && y < .998) { float e = abs(p.x) / .017; c = mix(c, c * .72 + lit * .16, .55 * smoothstep(1.25, .8, e)); c += lit * .22 * smoothstep(.3, 0., abs(e - .8)) * step(e, 1.25); }gl_FragColor = vec4(c * (1. - .35 * f), 1.); }' });
  { const P = lg.attributes.position; for (let i = 0; i < P.count; i++) P.setY(i, Math.min(P.getY(i) + .08, lh / 2)); lg.computeVertexNormals(); }   // level liquid surface, not a rounded block
  add(lg, juice, 0, .075 + lh / 2, 0, bottle, false);
  const shadow = new THREE.Mesh(new THREE.BoxGeometry(bw * .9, bh, bd * .8), new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false })); shadow.position.y = bh / 2; shadow.castShadow = true; bottle.add(shadow);
  const gold = new THREE.MeshStandardMaterial({ color: '#caa164', metalness: 1, roughness: .24, envMap: env, envMapIntensity: .8 }), black = new THREE.MeshPhysicalMaterial({ color: '#0d0c0b', roughness: .22, clearcoat: 1, clearcoatRoughness: .06, envMap: env, envMapIntensity: .55 });
  const cyl = (r, H, m, y, p = bottle) => add(new THREE.CylinderGeometry(r, r, H, 48), m, 0, y, 0, p); cyl(.115, .05, gold, bh + .02); cyl(.075, .1, gold, bh + .09); cyl(.055, .05, black, bh + .155); cyl(.013, bh * .24, new THREE.MeshStandardMaterial({ color: '#bfae94', roughness: .3, envMap: env }), bh * .89).castShadow = false;
  // blank label plate: the client's name goes here
  const foil = gold.clone(); foil.transparent = true;
  add(new RoundedBoxGeometry(.4, .3, .012, 3, .005), new THREE.MeshStandardMaterial({ color: '#17130f', roughness: .45, metalness: .3, envMap: env, envMapIntensity: .5, transparent: true }), 0, .47, bd / 2 + .006, bottle, false); for (const [y, l] of [[.11, .32], [-.11, .32]]) add(new THREE.BoxGeometry(l, .005, .004), foil, 0, .47 + y, bd / 2 + .014, bottle, false);
  const cap = new THREE.Group(); scene.add(cap); const [cw, ch, cd] = B.cap.size; add(new RoundedBoxGeometry(cw, ch, cd, 6, .022), black, 0, ch / 2, 0, cap); add(new THREE.BoxGeometry(cw + .004, .022, cd + .004), gold, 0, .05, 0, cap);
  // droplets on the glass and on the stone
  const r = rng(77), bead = new THREE.ShaderMaterial({ transparent: true, depthWrite: false,
    vertexShader: 'varying vec3 n, v; void main(){ n = normalMatrix * normal; vec4 q = modelViewMatrix * vec4(position, 1.); v = -q.xyz; gl_Position = projectionMatrix * q; }',
    // water bead: clear centre, dark rim, sun caught on one side and focused on the other
    fragmentShader: 'varying vec3 n, v; void main(){ vec3 N = normalize(n), V = normalize(v); float f = pow(1. - abs(dot(N, V)), 1.6); float s = pow(max(dot(N, normalize(vec3(-.45, .6, .66))), 0.), 60.) * 2.5, g = pow(max(dot(N, normalize(vec3(.4, -.6, .5))), 0.), 5.) * .4; vec3 c = vec3(.05, .025, .012) * f + vec3(1., .72, .42) * g + vec3(1., .93, .82) * s; gl_FragColor = vec4(c, clamp(f * .55 + g * .7 + s, 0., 1.)); }' }), sg = new THREE.SphereGeometry(1, 14, 10), drops = [];
  for (let i = 0; i < 150; i++) { const x = (r() - .5) * (bw - .12), y = .06 + r() * (bh - .14), s = .004 + r() ** 3 * .016; if (Math.abs(x) < .22 && Math.abs(y - .47) < .17) continue; const o = add(sg, bead, x, y, bd / 2 + s * .15, bottle, false); o.scale.set(s, s * (1 + r() * .4), s * .5); drops.push({ o, y, s }); }
  for (let i = 0; i < 130; i++) { const x = (r() - .5) * 2.7, z = (r() - .5) * 1.7, s = .008 + r() ** 3 * .035; if (Math.abs(x) < .5 && Math.abs(z) < .28) continue; add(sg, bead, x, by + .003, z, scene, false).scale.set(s, s * .35, s * (.8 + r() * .5)); }
  const drop = add(sg, bead, 0, 0, 0, scene, false);
  st.beam([-3.4, 3.9, -3.4], [.7, .1, .8], 1.5, { color: '#ffb873', power: .2 });
  // ripples in the water film where the drop lands, plus a small crown of splash beads
  const hit = new THREE.Vector3(-.82, by + .016, .5), HIT = .87, rip = new THREE.Mesh(new THREE.CircleGeometry(.62, 64), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { a: { value: -1 } },
    vertexShader: 'varying vec2 u; void main(){ u = uv * 2. - 1.; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: 'uniform float a; varying vec2 u; void main(){ if (a < 0.) discard; float d = length(u), f = a * .62, w = 0.; w = sin((d - f) * 46.) * exp(-pow((d - f + .12) * 6.5, 2.)); float side = dot(normalize(u + 1e-4), normalize(vec2(-.6, .8))); float k = w * exp(-a * 1.5) * (1. - smoothstep(.75, 1., d)) * smoothstep(.02, .12, d); vec3 c = side * k > 0. ? vec3(1., .72, .42) : vec3(.02, .015, .01); gl_FragColor = vec4(c, clamp(abs(k) * (.35 + .65 * abs(side)) * .7, 0., .6)); }' }));
  rip.rotation.x = -Math.PI / 2; rip.position.copy(hit); scene.add(rip); st.fx.push(rip);
  const crown = Array.from({ length: 16 }, (_, i) => { const a = i / 16 * 6.283 + r() * .3, v = .28 + r() * .3, o = add(sg, bead, 0, -9, 0, scene, false), s = .004 + r() * .006; o.scale.setScalar(s); return { o, vx: Math.cos(a) * v, vz: Math.sin(a) * v, vy: .55 + r() * .5 }; });
  const sliders = drops.filter(d => d.s > .0085 && d.y > .35).map(d => ({ ...d, wait: r() * .7, far: .1 + r() * .22 }));
  const sink = x => x <= 0 ? 0 : 1 - Math.exp(-1.6 * x) * (1 + 1.6 * x);     // slow to start, then runs, then rests
  st.time = t => {
    const a = t - HIT; rip.material.uniforms.a.value = a; rip.visible = a > 0 && a < 2.4;
    crown.forEach(c => { const y = c.vy * a - 2.6 * a * a; c.o.visible = a > 0 && y > -.01; c.o.position.set(hit.x + c.vx * a, hit.y + y, hit.z + c.vz * a); });
    sliders.forEach(d => { const k = sink(t - 7.45 - d.wait); d.o.position.y = Math.max(.05, d.y - d.far * k); d.o.scale.y = d.s * (1.2 + .8 * Math.sin(Math.min(1, k) * Math.PI)); });
    const up = (x, a, b) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
    juice.uniforms.sun.value = .5 + .35 * up(t, .87, 2.4) + .45 * up(t, 8.6, 11);       // the drop wakes the light; it swells on the pull-out
    pool.material.normalMap.offset.set(t * .02, t * .035);
  };
  st.pose = (capAt, dropAt) => { cap.position.fromArray(capAt); drop.position.set(dropAt[0], dropAt[1] + .045, dropAt[2]); drop.scale.set(.04, .056, .04); };
  return st;
}
