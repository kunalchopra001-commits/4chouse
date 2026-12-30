// The gate: every shot sheet must say "use: ..." or "skip: reason" for all 17 terms.
// usage: node check.js <job>/shot.json     (render.js also runs this before a full render)
const fs = require('fs');
const TERMS = {
  motion: ['easing', 'overshoot', 'follow_through', 'parallax', 'whip_pan', 'motion_blur'],
  look: ['textures', 'roughness_map', 'normal_map', 'ambient_occlusion', 'key_light', 'subsurface', 'emission_bloom', 'planar_reflection', 'volumetric_light', 'depth_of_field', 'filmic_tone'],
};
function check(file) {
  const s = JSON.parse(fs.readFileSync(file, 'utf8')), bad = [];
  for (const k of ['job', 'idea', 'fps', 'duration', 'camera']) if (!s[k]) bad.push(`missing "${k}"`);
  for (const [group, terms] of Object.entries(TERMS)) for (const t of terms) {
    const v = (s[group] || {})[t];
    if (typeof v !== 'string' || !/^(use|skip): *\S.{7,}/.test(v)) bad.push(`${group}.${t}: write "use: how" or "skip: why"`);
  }
  if (/^skip/.test((s.motion || {}).easing || '')) bad.push('motion.easing can never be skipped');
  return bad;
}
module.exports = { check, TERMS };
if (require.main === module) {
  const bad = check(process.argv[2]);
  if (bad.length) { console.error('SHOT SHEET NOT READY\n- ' + bad.join('\n- ')); process.exit(1); }
  console.log('shot sheet OK: all 17 terms decided');
}
