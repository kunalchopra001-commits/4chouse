# Motion kit: the 4C House code-only video workflow

Every motion video goes through the same five steps. No AI-generation credits are used.

| Step | What happens | File |
|---|---|---|
| 1. Shot sheet | The idea, the timing and a decision on all 17 terms below | `<job>/shot.json` |
| 2. Blocking | Blender builds grey boxes, the camera move and the main light. Approve the timing here | `block.py` → `blocking.mp4`, `blocking.json` |
| 3. Look | Three.js uses the same camera and adds materials and light | `lib/look.js` |
| 4. Motion polish | Easing, overshoot, swing, whip pans and blur | `lib/motion.js` |
| 5. Render and check | `render.js` refuses to run if any term is undecided, then the film gate | `check.js`, `render.js` |

Flat 2D pieces skip step 2 but still fill in the shot sheet: the six motion terms always apply, and most look terms become "skip: flat 2D style".

## The 17 terms in plain words

### Motion: how things move
| Term | What it does | How to ask for it | Usual setting |
|---|---|---|---|
| Easing | Starts and stops gently, never one flat speed | "ease it in", "softer landing" | `ease.out` for entrances, `ease.smooth` for camera |
| Overshoot | Goes slightly too far, then settles | "give it some bounce" | `overshoot(x, 1.7)`; 1 is subtle, 3 is cartoon |
| Follow-through | Loose parts keep swinging after the body stops | "let the lantern swing" | `followThrough(path, fps)`; `gain` sets how far it swings (0.35 default, 1 is wild) |
| Parallax | Near things pass faster than far things | "more depth when the camera moves" | slide the camera sideways; `parallax(x, depth)` in 2D |
| Whip pan | A very fast turn that hides a cut | "whip to the next scene" | `whip(t, start, .5)`; one or two per video |
| Motion blur | Fast things smear | "it looks jumpy, add blur" | `motionBlur()`: 8 samples, 20 for whip pans |

### Look: how things appear
| Term | What it does | How to ask for it | Best on |
|---|---|---|---|
| Textures | Real material on the surface | "make it look like brick" | everything in 3D |
| Roughness map | Which spots are shiny and which are dull | "make the road look wet" | floors, metal, packaging |
| Normal map | Fake bumps that catch the light | "more depth in the bricks" | brick, fabric, stone, leather |
| Ambient occlusion | Soft shadow in gaps and corners | "it looks like it's floating" | anything standing on something |
| Key light | The one main light: mood and shadows | "sunset from the left" | always choose one |
| Subsurface scattering | Light glows through thin or soft things | "make it glow from inside" | lanterns, skin, wax, leaves, fruit |
| Emission and bloom | The object gives off light, with a halo | "turn the sign on" | signs, screens, the 4C tile |
| Planar reflection | A flat surface mirrors the scene | "reflect it in the floor" | wet ground, glass, polished floors |
| Volumetric light | Haze makes the beam visible | "light rays", "misty" | night, dust, stage light |
| Depth of field | Subject sharp, background soft | "blur the background" | product and hero shots |
| Filmic tone | Bright areas fade softly, film-like contrast | "make it look like a movie" | last step on every 3D shot |

`demo/` shows every term switching on, one at a time.

## Rules of thumb
- Don't use everything at full strength. Choose the 2 or 3 terms that carry the shot and keep the rest quiet.
- One key light, one hero object, one main action per shot.
- Bloom, beams and blur are the easiest to overdo. If the 4C sign or a face washes out, turn them down first.
- ACES filmic tone pales strong colours. Set `stage.opt.brandSafe = true` when a logo or brand cyan must stay exact.
- Text and logos go in the HTML layer on top, not in the 3D scene, so blur and tone never touch them.

## Start a new job
Copy `demo/shot.json`, `demo/scene.js` and `demo/page.html` into a job folder and change them. Setup, once per session:

```bash
cd templates/motion-kit && npm install && python3 -m venv /tmp/bl && /tmp/bl/bin/pip install bpy
```

`bpy` is Blender as a Python package (about 430 MB, Python 3.13 for version 5.x). In a cloud session Playwright is already installed: run `npm install three@0.170 --prefix /tmp/nm` and `export NODE_PATH=/tmp/nm/node_modules:$(npm root -g)` instead of `npm install`.

Then, from this folder:

```bash
node check.js <job>/shot.json
```

```bash
/tmp/bl/bin/python block.py <job> --draft
```

```bash
TIMES=1,3,5 node render.js <job> page.html <job>/stills
```

```bash
node render.js <job> page.html <job>/out.mp4
```

The demo's blocking section also needs the grey frames: `block.py demo --from 36 --to 42 --keep-frames`.

## shot.json
- Axes: x right, y up, z towards the viewer. Metres and seconds.
- `blocks`: grey shapes with a `size` and either `at` or `keys`. Name them the same as the real objects.
- `shape`: `box`, `cylinder`, `tube`, `cone`, `cup`, `sphere` or `ring`. `parent` makes a part travel with another block (a spout on a kettle); `pivot` sets the hinge (a lid).
- Keys can hold `turn`, `tilt`, `pitch` (degrees) and `grow` (1 = full size). Anything left out keeps its last value.
- Check stills first: `block.py <job> --times 1,5,9 --samples 6`. For a brighter set, give `key_light` a `sky` value of about 0.75.
- `camera.keys`: `at`, `look`, `lens` (24 wide, 50 normal, 85 close-up). `camera.focus` names the block to keep sharp.
- `ease` on a key describes the move into it: `smooth`, `out`, `in`, `overshoot`, `whip`, `linear` or `hold` (a cut).
- Each term is `"use: how"` or `"skip: why"`.

## Known limits
- Subsurface, beams and wet reflections are fast approximations, not physically exact.
- Grey video takes about 0.7 s a frame on a 4-core cloud machine.
- Blender only does the blocking. For a slower, more realistic final, Blender's Cycles could render it, but we haven't set that up.
