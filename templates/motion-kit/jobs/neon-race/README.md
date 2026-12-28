# Neon race template

A 25-second vertical reel (1080×1920, 24 fps), all in code: dive through a 0 into a neon city, two bikes race through six gates, the camera climbs, and the track lights up into the 4C logo and end card. First posted 29 Dec 2026; Kunal called it "perfect", music included. No AI credits needed.

This is a production tool and is **not** part of the website deploy. In captions call it a "neon race", never "Tron" (a Disney film name).

## Make a new version

1. Copy this folder next to it, under `templates/motion-kit/jobs/` (keep client versions out of this public repo).
2. Edit `config.json`: six gates (words, colour, shape) and the end-card text. Shapes: `site` browser window, `reel` play, `tik` music note, `fb` post, `chat` chat bubble dots, `lead` house with target. Short words read best; the gates pass in about a second.
3. `./make.sh stills /tmp/look 5.0,9.5,13.7,20.3,24` and check the pictures.
4. `./make.sh film /tmp/neon.mp4`, then an independent review before showing it.

Set-up (node packages, Blender's `bpy`) is in `../../README.md`. `film` also needs numpy and scipy. Point `PY` at the right python.

## What takes more work

- **A different logo.** `logo.py` traces `icon-512.png`, but the crop, the corner points of the 4 and the "two letters" idea are written for the 4C logo. Another logo needs that file adapted, then `gen.py` and a bake. Changing only the picture is not enough.
- **Gate timing, camera, road:** `gen.py` (`GT` = gate times, `K` = camera), then `./make.sh bake`. Move the matching hits in `audio.py` (`G`); gates sit on the beat at 160 bpm, 1.5 s a bar.
- **The city:** `world.js`. **Bikes, gates, trails, motion blur, end card:** `film.html`.

## Files

`shot.json`, `paths.json`, `blocking.json`, `logo.json` and `logo.png` are generated. They are kept so the film renders without Blender. `flash.py` lists the biggest one-frame pops: the zero ring at 2.5–2.6 s is normal, anything new needs a look.

Lessons from the build: "neon race" in `.claude/skills/motion-video/SKILL.md`.
