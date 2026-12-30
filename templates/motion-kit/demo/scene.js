// The demo set: brick shopfront, wet pavement, city behind, and a delivery trolley with a paper lantern.
import { createStage, textures, rng } from '/kit/lib/look.js';
export function build(w, h, shot) {
  const st = createStage(w, h), { THREE, scene, surface } = st, T = (g, m, x, y, z, p = scene) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; p.add(o); return o; };
  const box = (x, y, z) => new THREE.BoxGeometry(x, y, z);
  const k = shot.key_light; st.key.position.set(...k.at); st.key.target.position.set(...k.look);
  st.wetFloor({ set: textures.wetGround(), repeat: [30, 30], roughness: .85 });
  // wall (matches the "wall" block)
  const brick = textures.brick(); T(box(5.2, 5, .4), surface({ set: brick, repeat: [3.4, 3.6], roughness: .8 }), -1.9, 2.5, -1.5);
  const dark = surface({ color: '#1b1d20', plain: '#777', roughness: .4, metalness: .5 });
  // shop window with warm light and shelves
  T(box(1.5, 1.5, .1), dark, -1.35, 1.35, -1.28); const glass = surface({ color: '#ffcf8a', plain: '#a8a8a8', glow: '#ff9d3c' }); glass.userData.glow = .35; T(box(1.36, 1.36, .02), glass, -1.35, 1.35, -1.22);
  for (const y of [1.0, 1.5]) T(box(1.36, .04, .06), dark, -1.35, y, -1.2); T(box(.04, 1.36, .05), dark, -1.35, 1.35, -1.2);
  // 4C tile sign (brand cyan) on the wall
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, 256, 256); g.fillStyle = '#000'; g.font = '900 138px Montserrat'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('4C', 128, 136);
  const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace;
  const r = .16, s = .31, sh = new THREE.Shape(); sh.moveTo(-s + r, -s); sh.lineTo(s - r, -s); sh.quadraticCurveTo(s, -s, s, -s + r); sh.lineTo(s, s - r); sh.quadraticCurveTo(s, s, s - r, s); sh.lineTo(-s + r, s); sh.quadraticCurveTo(-s, s, -s, s - r); sh.lineTo(-s, -s + r); sh.quadraticCurveTo(-s, -s, -s + r, -s);
  const sg = new THREE.ExtrudeGeometry(sh, { depth: .07, bevelEnabled: false }), uv = sg.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, sg.attributes.position.getX(i) / (2 * s) + .5, sg.attributes.position.getY(i) / (2 * s) + .5);
  const sign = surface({ color: '#00d9ff', plain: '#9a9a9a', glow: '#00d9ff', roughness: .4 }); sign.map = tx; sign.emissiveMap = tx; sign.userData.glow = .3; T(sg, sign, .2, 2.3, -1.27);
  // city: lit windows, fixed by seed
  shot.blocks.filter(b => b.name.startsWith('city')).forEach((b, i) => {
    const q = rng(40 + i), e = document.createElement('canvas'); e.width = 96; e.height = 288; const x = e.getContext('2d'); x.fillStyle = '#000'; x.fillRect(0, 0, 96, 288);
    for (let a = 0; a < 8; a++) for (let d = 0; d < 24; d++) if (q() > .52) { x.fillStyle = q() > .25 ? `hsl(${32 + q() * 12},90%,${45 + q() * 25}%)` : '#9fdcff'; x.fillRect(a * 12 + 3, d * 12 + 3, 6, 7); }
    const t = new THREE.CanvasTexture(e); t.colorSpace = THREE.SRGBColorSpace; const m = surface({ color: '#23262b', plain: '#6c6c6c', glow: '#fff' }); m.emissiveMap = t; m.userData.glow = .45; T(box(...b.size), m, b.at[0], b.size[1] / 2, b.at[2]);
  });
  // street lamp just out of frame, its visible beam in frame
  st.beam([1.75, 3.9, .9], [-.25, 0, -.1], 1.25, { color: '#ffc27a', power: .3 });
  // trolley
  const tr = new THREE.Group(); scene.add(tr); const metal = surface({ color: '#8d949c', plain: '#9a9a9a', roughness: .35, metalness: .8 }), card = textures.cardboard(), B = (x, y, z, px, py, pz, ry = 0) => { const o = T(box(x, y, z), surface({ set: card, roughness: .85, plain: '#a5a5a5' }), px, py, pz, tr); o.rotation.y = ry; };
  T(box(.95, .05, .6), metal, 0, .2, 0, tr); const wheels = [];
  for (const x of [-.36, .36]) for (const z of [-.24, .24]) { const o = T(new THREE.CylinderGeometry(.085, .085, .05, 24), dark, x, .087, z, tr); o.rotation.x = Math.PI / 2; for (const a of [0, 1]) { const s = T(box(.14, .056, .02), metal, 0, 0, 0, o); s.rotation.y = a * Math.PI / 2; } wheels.push(o); }
  B(.5, .4, .46, -.17, .43, 0, .04); B(.34, .3, .4, .28, .38, .02, -.08); B(.4, .3, .36, -.14, .785, 0, -.1); B(.24, .22, .28, .28, .645, 0, .16);
  T(box(.035, 1.75, .035), metal, -.45, 1.08, -.2, tr); T(box(.72, .03, .03), metal, -.11, 1.94, -.2, tr);
  const hang = new THREE.Group(); hang.position.set(.22, 1.93, -.2); tr.add(hang); T(box(.008, .2, .008), dark, 0, -.1, 0, hang);
  const lg = new THREE.SphereGeometry(.2, 48, 40); const P = lg.attributes.position; for (let i = 0; i < P.count; i++) { const y = P.getY(i), k = 1 + .025 * Math.cos(y * 110); P.setX(i, P.getX(i) * k); P.setZ(i, P.getZ(i) * k); P.setY(i, y * .95); } lg.computeVertexNormals();
  const paper = T(lg, surface({ color: '#ff7a4a', plain: '#b5b5b5', inside: '#ff6a28', roughness: .9 }), 0, -.39, 0, hang); paper.castShadow = false;
  for (const y of [-.2, -.58]) T(new THREE.CylinderGeometry(.075, .075, .03, 24), dark, 0, y, 0, hang);
  const tassel = new THREE.Group(); tassel.position.y = -.59; hang.add(tassel); T(new THREE.CylinderGeometry(.008, .03, .17, 10), surface({ color: '#ffc94d', plain: '#999' }), 0, -.09, 0, tassel);
  const glow = new THREE.PointLight('#ff8a4a', 0, 4, 1.8); glow.position.y = -.39; hang.add(glow);
  st.pose = (x, swing = 0, tail = swing) => { tr.position.x = x; wheels.forEach(o => o.rotation.y = -x / .085); hang.rotation.z = swing; tassel.rotation.z = tail - swing; };
  const set = st.set; st.set = l => { set(l); glow.intensity = 1.6 * (l.subsurface ?? 0); };
  return st;
}
