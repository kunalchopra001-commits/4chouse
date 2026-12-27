// The eleven look terms for Three.js. Each one is a strength from 0 to 1 passed to stage.set({...}).
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { Reflector } from 'three/addons/objects/Reflector.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

export const PLAIN = { textures: 0, roughness_map: 0, normal_map: 0, ambient_occlusion: 0, key_light: 0, subsurface: 0, emission_bloom: 0, planar_reflection: 0, volumetric_light: 0, depth_of_field: 0, filmic_tone: 0 };
export const FULL = Object.fromEntries(Object.keys(PLAIN).map(k => [k, 1]));
export const rng = seed => () => { seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };

// ---- texture sets: draw colour, height and roughness; the normal map is worked out from the height ----
export function maps(size, draw, bump = 2) {
  const mk = () => { const c = document.createElement('canvas'); c.width = c.height = size; return c.getContext('2d', { willReadFrequently: true }); };
  const [col, hgt, rgh] = [mk(), mk(), mk()]; draw(col, hgt, rgh, size);
  const h = hgt.getImageData(0, 0, size, size).data, n = mk(), im = n.createImageData(size, size), at = (x, y) => h[((y + size) % size * size + (x + size) % size) * 4] / 255;
  for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) {
    const v = new THREE.Vector3((at(x - 1, y) - at(x + 1, y)) * bump, (at(x, y + 1) - at(x, y - 1)) * bump, 1).normalize(), i = (y * size + x) * 4;
    im.data[i] = v.x * 127 + 128; im.data[i + 1] = v.y * 127 + 128; im.data[i + 2] = v.z * 127 + 128; im.data[i + 3] = 255;
  }
  n.putImageData(im, 0, 0);
  const tex = (g, srgb) => { const t = new THREE.CanvasTexture(g.canvas); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 4; if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t; };
  return { map: tex(col, true), normalMap: tex(n), roughnessMap: tex(rgh) };
}
const speck = (g, r, n, s, col) => { for (let i = 0; i < n; i++) { g.fillStyle = col(r()); g.fillRect(r() * g.canvas.width, r() * g.canvas.height, 1 + r() * s, 1 + r() * s); } };
export const textures = {
  brick: (seed = 1) => maps(512, (c, h, g, S) => {
    const r = rng(seed), rows = 8, cols = 4, bh = S / rows, bw = S / cols, m = 7;
    c.fillStyle = '#6d645c'; c.fillRect(0, 0, S, S); h.fillStyle = '#333'; h.fillRect(0, 0, S, S); g.fillStyle = '#f4f4f4'; g.fillRect(0, 0, S, S);
    for (let y = 0; y < rows; y++) for (let x = 0; x < cols; x++) {
      const k = r(), lift = 165 + r() * 80 | 0, rough = 130 + r() * 90 | 0;
      for (const o of [0, -S]) { const px = x * bw + (y % 2) * bw / 2 + o + m / 2, py = y * bh + m / 2;
        c.fillStyle = `hsl(${10 + k * 10},${38 + k * 14}%,${27 + k * 13}%)`; c.fillRect(px, py, bw - m, bh - m);
        h.fillStyle = `rgb(${lift},${lift},${lift})`; h.fillRect(px, py, bw - m, bh - m); g.fillStyle = `rgb(${rough},${rough},${rough})`; g.fillRect(px, py, bw - m, bh - m); }
    }
    speck(c, r, 9000, 2, v => `rgba(${v > .5 ? 255 : 0},${v > .5 ? 230 : 0},${v > .5 ? 200 : 0},.09)`); speck(h, r, 6000, 3, v => `rgba(0,0,0,${v * .22})`);
  }, 3),
  // Dark patches in the roughness map are wet (shiny); light ones are dry.
  wetGround: (seed = 2) => maps(512, (c, h, g, S) => {
    const r = rng(seed); c.fillStyle = '#4b4a4a'; c.fillRect(0, 0, S, S); h.fillStyle = '#999'; h.fillRect(0, 0, S, S); g.fillStyle = '#c8c8c8'; g.fillRect(0, 0, S, S);
    speck(c, r, 16000, 2, v => `rgba(${v * 255},${v * 250},${v * 240},.13)`); speck(h, r, 12000, 2, v => `rgba(${v * 255},${v * 255},${v * 255},.35)`);
    for (let i = 0; i < 24; i++) { const x = r() * S, y = r() * S, R = 40 + r() * 90; for (const ox of [-S, 0, S]) for (const oy of [-S, 0, S]) {
      const q = (ctx, a) => { const d = ctx.createRadialGradient(x + ox, y + oy, R * .35, x + ox, y + oy, R); d.addColorStop(0, a); d.addColorStop(1, a.replace(/[\d.]+\)$/, '0)')); ctx.fillStyle = d; ctx.fillRect(x + ox - R, y + oy - R, R * 2, R * 2); };
      q(g, 'rgba(10,10,10,.95)'); q(c, 'rgba(10,10,14,.4)'); q(h, 'rgba(120,120,120,.9)'); } }
    for (const k of [0, S / 2]) for (const ctx of [c, h]) { ctx.fillStyle = ctx === h ? '#222' : 'rgba(0,0,0,.6)'; ctx.fillRect(k, 0, 3, S); ctx.fillRect(0, k, S, 3); }
  }, 1.2),
  cardboard: (seed = 3) => maps(256, (c, h, g, S) => {
    const r = rng(seed); c.fillStyle = '#b98a58'; c.fillRect(0, 0, S, S); h.fillStyle = '#888'; h.fillRect(0, 0, S, S); g.fillStyle = '#dedede'; g.fillRect(0, 0, S, S);
    for (let x = 0; x < S; x += 8) { c.fillStyle = 'rgba(80,50,20,.10)'; c.fillRect(x, 0, 3, S); h.fillStyle = 'rgba(255,255,255,.22)'; h.fillRect(x, 0, 4, S); }
    speck(c, r, 2500, 3, v => `rgba(${v > .5 ? 255 : 60},${v > .5 ? 220 : 40},${v > .5 ? 170 : 20},.12)`);
    c.fillStyle = 'rgba(240,215,170,.75)'; c.fillRect(0, S * .44, S, S * .12); g.fillStyle = '#555'; g.fillRect(0, S * .44, S, S * .12);
  }, 1),
};

export function createStage(w, h, { ground = '#0c0b0a', exposure = 1.1 } = {}) {
  const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true }); renderer.setSize(w, h, false);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.toneMappingExposure = exposure;
  const scene = new THREE.Scene(); scene.background = new THREE.Color(ground);
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture;
  const camera = new THREE.PerspectiveCamera(40, w / h, .1, 80);
  const U = Object.fromEntries(['uTex', 'uRough', 'uSSS', 'uRefl'].map(k => [k, { value: 0 }])), normals = [], glows = [], beams = [];
  const hemi = new THREE.HemisphereLight('#cfe4ff', '#7a6a5a', 1), fill = new THREE.DirectionalLight('#dfe9ff', 1); fill.position.set(-2, 3, 5);
  const key = new THREE.SpotLight('#ffd9a0', 0, 0, .55, .6, 1.4); key.castShadow = true; key.shadow.mapSize.set(1024, 1024); key.shadow.bias = -.0004; key.shadow.normalBias = .03; key.shadow.radius = 4;
  scene.add(hemi, fill, key, key.target);

  // TEXTURES, ROUGHNESS MAP, NORMAL MAP, SUBSURFACE live inside the material
  function surface({ set, color = '#fff', plain = '#8f8f8f', roughness = .75, metalness = 0, repeat = [1, 1], glow, inside, reflect }) {
    const m = new THREE.MeshStandardMaterial({ color, roughness, metalness });
    if (set) for (const k of ['map', 'normalMap', 'roughnessMap']) { m[k] = set[k].clone(); m[k].repeat.set(...repeat); m[k].needsUpdate = true; }
    if (set) normals.push(m); if (glow) { m.emissive.set(glow); m.emissiveIntensity = 0; glows.push(m); }
    const plainC = new THREE.Color(plain), sss = new THREE.Color(inside || '#000');
    m.onBeforeCompile = s => {
      Object.assign(s.uniforms, U, { uPlain: { value: plainC }, uInside: { value: sss } }, reflect ? { tRefl: { value: reflect.getRenderTarget().texture }, mRefl: reflect.material.uniforms.textureMatrix } : {});
      if (reflect) s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform mat4 mRefl; varying vec4 vRefl;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvRefl = mRefl * vec4(position, 1.);');
      s.fragmentShader = s.fragmentShader
        .replace('#include <common>', `#include <common>\nuniform float uTex, uRough, uSSS, uRefl; uniform vec3 uPlain, uInside;${reflect ? 'uniform sampler2D tRefl; varying vec4 vRefl;' : ''}`)
        .replace('#include <map_fragment>', '#include <map_fragment>\ndiffuseColor.rgb = mix(uPlain, diffuseColor.rgb, uTex);')
        .replace('#include <roughnessmap_fragment>', `float roughnessFactor = roughness;\n#ifdef USE_ROUGHNESSMAP\nroughnessFactor = mix(roughness, texture2D(roughnessMap, vRoughnessMapUv).g, uRough);\n#endif`)
        // light travels through thin material: strongest where we look straight through it, deeper and redder at the edges
        .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>\n{ float thin = pow(saturate(dot(normal, normalize(vViewPosition))), 1.4); totalEmissiveRadiance += uSSS * uInside * mix(vec3(.55, .16, .05), vec3(1.), thin) * (.25 + thin); }`)
        .replace('#include <opaque_fragment>', reflect ? `{ vec2 uv = vRefl.xy / vRefl.w + normal.xz * .015; float wet = 1. - smoothstep(.12, .8, roughnessFactor), sp = .003 + roughnessFactor * .02; vec3 c = vec3(0.); float tot = 0., lod = log2(max(1., sp * 3. * float(textureSize(tRefl, 0).y)));  // blurrier copies, so bright spots never repeat as bars
            for (int i = -2; i <= 2; i++) for (int j = -2; j <= 2; j++) { float k = exp(-float(i * i + j * j) * .55); c += min(textureLod(tRefl, uv + vec2(float(i), float(j) * 2.) * sp, lod).rgb, vec3(1.6)) * k; tot += k; }
            float fres = .25 + .75 * pow(1. - saturate(dot(normal, normalize(vViewPosition))), 2.); outgoingLight += c / tot * wet * fres * uRefl; }\n#include <opaque_fragment>` : '#include <opaque_fragment>');
    };
    m.customProgramCacheKey = () => 'kit' + !!reflect; return m;
  }

  // PLANAR REFLECTION: a second camera under the floor, mixed in only where the ground is wet
  let mirror = null, floor = null;
  function wetFloor({ size = 60, set, repeat = [24, 24], roughness = .8, color } = {}) {
    const g = new THREE.PlaneGeometry(size, size); mirror = new Reflector(g, { textureWidth: w / 2, textureHeight: h / 2, multisample: 0, clipBias: .003 }); Object.assign(mirror.getRenderTarget().texture, { generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter });
    mirror.rotation.x = -Math.PI / 2; mirror.updateMatrixWorld(); floor = new THREE.Mesh(g, surface({ set, repeat, roughness, color, reflect: mirror }));
    floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor); return floor;
  }

  // VOLUMETRIC LIGHT: a visible beam from a lamp, brightest near the source, with slow drifting haze
  function beam(from, to, radius, { color = '#ffd9a0', power = .5 } = {}) {
    const a = new THREE.Vector3(...from), b = new THREE.Vector3(...to), len = a.distanceTo(b), g = new THREE.CylinderGeometry(.06, radius, len, 48, 1, true); g.translate(0, -len / 2, 0);
    const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { k: { value: 0 }, c: { value: new THREE.Color(color) }, time: { value: 0 } },
      vertexShader: 'varying vec3 n, v, p; varying float d; void main(){ d = 1. - uv.y; p = position; n = normalMatrix * normal; vec4 q = modelViewMatrix * vec4(position, 1.); v = -q.xyz; gl_Position = projectionMatrix * q; }',
      fragmentShader: 'uniform float k, time; uniform vec3 c; varying vec3 n, v, p; varying float d; void main(){ float e = pow(abs(dot(normalize(n), normalize(v))), 2.2); float haze = .8 + .2 * sin(p.x * 5. + time * .7) * sin(p.y * 3. - time * .5 + p.z * 4.); gl_FragColor = vec4(c * k * e * haze * pow(1. - d, 1.4) * smoothstep(0., .45, d), 1.); }' });
    const o = new THREE.Mesh(g, m); o.position.copy(a); o.quaternion.setFromUnitVectors(new THREE.Vector3(0, -1, 0), b.clone().sub(a).normalize()); o.userData.power = power; beams.push(o); scene.add(o); return o;
  }
  // Beams are light, not objects: hide them while AO and focus measure the scene. Add flat see-through effects (ripples, glints) to stage.fx for the same reason.
  const fx = [];
  const solidOnly = pass => { const r = pass.render.bind(pass); pass.render = (...a) => { const on = fx.filter(o => o.visible); on.forEach(o => o.visible = false); beams.forEach(b => b.visible = false); r(...a); on.forEach(o => o.visible = true); beams.forEach(b => b.visible = L.volumetric_light > 0); }; return pass; };

  const composer = new EffectComposer(renderer); const ao = solidOnly(new GTAOPass(scene, camera, w, h)), dof = solidOnly(new BokehPass(scene, camera, { focus: 5, aperture: .004, maxblur: .012 })), bloom = new UnrealBloomPass(new THREE.Vector2(w, h), .5, .55, 1), tone = new OutputPass();
  ao.updateGtaoMaterial({ radius: .35, distanceExponent: 1.4, thickness: 1, scale: 1.2, samples: 12 });
  [new RenderPass(scene, camera), ao, dof, bloom, tone].forEach(p => composer.addPass(p));
  composer.renderTarget1.samples = composer.renderTarget2.samples = 4;
  const L = { ...PLAIN }; const opt = { night: 1, keyPower: 60, glowPower: 1.5, bloom: .28, aperture: .0035 };
  function set(l) {
    Object.assign(L, l); U.uTex.value = L.textures; U.uRough.value = L.roughness_map; U.uSSS.value = L.subsurface * .7; U.uRefl.value = L.planar_reflection;
    normals.forEach(m => m.normalScale.setScalar(L.normal_map * 1.3)); ao.enabled = L.ambient_occlusion > 0; ao.blendIntensity = L.ambient_occlusion;
    const d = 1 - .82 * L.key_light * opt.night; hemi.intensity = 1.5 * d; fill.intensity = 1.3 * d; scene.environmentIntensity = .5 * d; key.intensity = opt.keyPower * L.key_light;
    glows.forEach(m => m.emissiveIntensity = opt.glowPower * L.emission_bloom * (m.userData.glow ?? 1)); bloom.enabled = L.emission_bloom > 0; bloom.strength = opt.bloom * L.emission_bloom;
    beams.forEach(b => { b.visible = L.volumetric_light > 0; b.material.uniforms.k.value = b.userData.power * L.volumetric_light; });
    dof.enabled = L.depth_of_field > 0; dof.uniforms.aperture.value = opt.aperture * L.depth_of_field;
    // FILMIC TONE: ACES rolls bright areas off softly; without it they clip to flat white.
    // ACES pales strong colours, so set stage.opt.brandSafe = true when a logo or brand colour must stay exact.
    const tm = L.filmic_tone > .5 ? (opt.brandSafe ? THREE.NeutralToneMapping : THREE.ACESFilmicToneMapping) : THREE.LinearToneMapping; renderer.toneMapping = tm; renderer.toneMappingExposure = exposure * (tm === THREE.ACESFilmicToneMapping ? 1.1 : 1);
  }
  function draw({ focus = 5, time = 0 } = {}) {
    dof.uniforms.focus.value = focus; beams.forEach(b => b.material.uniforms.time.value = time); camera.updateMatrixWorld();
    if (mirror && L.planar_reflection > 0) { floor.visible = false; mirror.onBeforeRender(renderer, scene, camera); floor.visible = true; }
    composer.render();
  }
  function resize(W, H) { renderer.setSize(W, H, false); composer.setSize(W, H); dof.uniforms.aspect.value = camera.aspect = W / H; camera.updateProjectionMatrix(); }
  // Camera from Blender's blocking.json
  function blenderCamera(c) { camera.position.fromArray(c.p); camera.quaternion.fromArray(c.q); camera.fov = c.fov; camera.updateProjectionMatrix(); return c.focus; }
  resize(w, h); set(PLAIN);
  return { THREE, renderer, scene, camera, key, hemi, fill, opt, surface, wetFloor, beam, fx, set, draw, resize, blenderCamera, canvas: renderer.domElement };
}
