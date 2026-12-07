# Particle-face reel template

Turns one front-on portrait and a voiceover into a 9:16 reel. The portrait becomes about 75,000 glowing particles. The face talks in sync with the voice, blinks and smiles, and the shoulders morph into simple icons (calendar, chat, chart, text) between lines. A 4C House end card closes the reel.

First made for "Automate your marketing plan" (Dec 2026). This is v3 of that look.

**v3 changes from v2**
- The face follows a MediaPipe 478-point face mesh, so the chin edge stays crisp and the jaw never tears from the neck.
- Hair is drawn as short strands that follow the real hair direction.
- Ordered dithering on a jittered grid replaces random dots: smoother skin, sharper eyes.
- Blinks close the full eye, including the iris. The mouth opens with a dark gap.

This folder is a production tool. It is **not** part of the website deploy, so never add it to the Netlify folder.

## One job = one folder

Keep job folders outside the repo (for example in the scratchpad). Faces and voiceovers are client or campaign material.

| File | What it is |
|---|---|
| `face.png` | Front-on portrait, mouth closed, plain dark background, shoulders visible, 9:16 (960×1696 works). **Use a fictional AI person or someone who has signed a release.** |
| `vo.mp3` | Voiceover (ElevenLabs). |
| `words.json` | `[[word, start_s, end_s], ...]` word timings, for example from ElevenLabs timestamps or a transcription. Spell numbers and acronyms the way they sound ("two", "ayem", "see") so the mouth shapes match. |
| `config.json` | Timing, captions, scenes and camera (below). |
| `music.mp3` | Optional music bed. It is ducked under the voice automatically. |

### config.json

```json
{
  "duration": 24.8,              // seconds of face footage (the VO length + vo_offset + about 1.2 s)
  "vo_offset": 1.0,              // the VO starts this many seconds in (the face forms first)
  "label": "AI-generated face · AI voice · Fictional person",
  "end_footer": "AI-generated face and voice by 4C House · Fictional person",
  "particles": {"face": 56000, "hair": 10000, "body": 11000},
  "face_width_px": 330,          // face width on the 540×960 canvas
  "nose_screen": [270, 440],     // where the nose tip sits
  "jaw": 0.36,                   // how far the mouth opens (optional)
  "captions": [[1.45, 3.65, "Still running your marketing plan <b>by hand?</b>"]],
  "scenes": [{"t": 5.9, "type": "calendar"}, {"t": 9.35, "type": "chat", "label": "2 AM"},
             {"t": 13.05, "type": "chart", "label": "MON"}, {"t": 16.35, "type": "home"},
             {"t": 21.15, "type": "text", "text": "4CHOUSE", "sub": ".COM"}],
  "brow_words": ["hand", "automate"],          // words that get a brow lift and a small nod
  "smile": [[17.6, 24.2, 0.8]],               // [start, end, strength]
  "blinks": [3.1, 6.9, 11.6],                 // seconds
  "camera": [[0, 1.4, 16, 13.5, 0.15, 0.15]], // [t0, t1, dist0, dist1, height0, height1, orbit0, orbit1]; null = keep
  "dissolve_at": 24.2
}
```

The JSON file itself must not contain comments. A full working example is `example-config.json`.

- Captions use `<b>` for the yellow highlight words.
- The scene types are `calendar`, `chat`, `chart`, `text` and `home` (back to shoulders). To add a new icon, add a drawing function to `DRAW` in `face.html`.

## Make it

```bash
cd templates/particle-face && npm install          # once (or set THREE_JS=/path/to/three.module.js)
pip install mediapipe scipy numpy pillow           # once
apt-get install -y libegl1 libgles2                # once, Linux only (MediaPipe needs them)
./make.sh /path/to/job [out.mp4]
```

`make.sh` runs four steps:
1. `prep.py`: finds the face mesh and the hair/face/body masks, places the particles and works out the loudness envelope. Takes about 5 s.
2. `render.js`: renders `face.html` frame by frame at 24 fps. Takes about 10 min for 25 s on CPU.
3. Renders `endcard.html` (5.5 s).
4. Crossfades into the end card, mixes the VO with ducked music and normalises to -14 LUFS.

To check a few frames before the full render:

```bash
TIMES=3.2,7.1,18.5 node render.js /path/to/job face.html /path/to/job/stills
```

Then run the film gate (`.claude/skills/motion-video/tools/film-gate/film_gate.py`) on the result.

## Rules

- Label it as AI: on-screen label plus end-card footer, as set in the config.
- Never present an AI face as a real customer or a real person.
- Brand rules: `brand/4C-House-Brand-Book.md`.
