# Motion-video tools borrowed from open-source skills

Both are MIT-licensed; each folder keeps the original LICENSE. They were scanned before copying (1 Dec 2026). Neither uses the network; they run ffmpeg locally and nothing else.

## crayon/ (from cloveric/claude-drawing-skill @ 6af36dc)
- `crayon.py` and `core.py` simulate a wax crayon on rough paper. Needs numpy and Pillow only.
  - The paper has a "tooth" (tiny bumps).
  - Wax only catches on the peaks, so a light stroke leaves white specks and a hard one fills in.
  - Layers build up, and wax is semi-transparent, so colour mixes with the colour underneath.
  - `scribble()` colours in an area like a child would; `line()` draws a wobbly outline; `write()` does crayon lettering.
- `example_eid55_render.py` is the Eid Al Etihad 55 crayon film (v2). It shows how to:
  - use their paper and wax model with our own line art and drawing order;
  - move a camera across a mural, so landmarks don't just fade in and out on the spot.
- **Gotchas we hit:**
  - White wax barely shows on beige with their colour mix, so brighten the white stripe on purpose.
  - Fading a stroke by lowering its pressure makes it break into specks. Fade it with opacity instead.
  - Draw a fast-moving line as one polyline. Separate dots leave gaps.

## film-gate/ (from alchaincyf/huashu-art-motion @ 9febcec)
`film_gate.py` reads a finished MP4 and checks for "slideshow feel". Its messages are in Chinese. Run it like this:

```sh
python3 -m venv /tmp/gv && /tmp/gv/bin/pip -q install numpy opencv-python-headless
/tmp/gv/bin/python -I film_gate.py video.mp4 --no-template
```

| Result line | Meaning |
|---|---|
| 结论：门禁通过 | Passed |
| 黄灯 | Amber: fine to post, but look at the flagged parts |
| 红灯，不出片 | Red: reads like a slideshow, don't ship |

**What it measures:**
1. The share of frames with real motion inside a shot. Below 3.5% is red; below 6% is amber. Fades and cuts don't count.
2. Empty, flat frames in the middle of the video.
3. Too much blue-purple gradient (the "AI look").

**How far to trust it:**
- It was calibrated on one creator's 13 landscape explainer films. It's a useful warning, not a verdict.
- Videos under 20 s only get a warning on the motion test.
