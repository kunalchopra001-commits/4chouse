---
name: motion-video
description: Standing workflow for every motion video, animation, reel, end card, explainer or animated graphic for 4C House or its clients. Use it whenever the user asks for any moving visual, before choosing how to build it. It checks whether lemo-opuscar, GSAP, Remotion or Three.js (the four approved toolkits) would make a better video, then runs the motion-kit workflow (shot sheet, Blender blocking, look, motion polish) and applies the 4C House brand book.
---

# Motion video: standard setting

Kunal (4C House of Advertising) asked that every motion video request starts here. Before planning or building, run the toolkit check below, then tell him in one or two lines which toolkit(s) you will use and why. If none fits, say so and use the usual route (Higgsfield AI footage, or HTML/GSAP frames rendered with Playwright and ffmpeg).

## Step 1: Toolkit check

Go through all four. For each, decide "use", "use for part" or "not needed".

### 1. lemo-opuscar (github.com/lemomo-ai/lemo-opuscar, MIT)
Code-rendered films in 66 library styles (watercolour, Swiss motion graphics, Ukiyo-e, LiDAR survey and more), with directing, music, voice and mixing. It can also turn a library style into a saved custom style.
- **Use when:** an explainer or story film, a stylised brand piece, anything that should look illustrated or designed rather than filmed, or when exact text and colours matter and no AI-generation credits should be spent.
- **Not for:** photorealistic footage of people, places or products (use Higgsfield for that).
- **Setup:** `claude plugin marketplace add lemomo-ai/lemo-opuscar` then `claude plugin install lemo-opuscar@lemolab`; or clone the repo and work in it. Needs Node 20+, ffmpeg 7+, Python 3.11+. If only ffmpeg 6 is available, say so before relying on it.
- **Brand:** a saved "4C House" style built from `brand/4C-House-Brand-Book.md` is the preferred base once it exists.

### 2. GSAP skills (greensock/gsap-skills, MIT)
Official guidance for the GSAP animation library, which 4chouse.com already uses.
- **Use when:** animated titles, end cards, logo reveals, kinetic type, UI demos (WhatsApp chats, dashboards), the network background, website animation, or any HTML frame-by-frame render.
- **Default for:** every 4C House end card and text overlay.

### 3. Remotion skills (remotion-dev/skills)
Videos built from React code, good for templates and data.
- **Use when:** the same format is needed many times with different text, data or clients (property reels, monthly report videos, captioned versions of posts, batch ad variations).
- **Licence check:** free for companies of up to 3 people; above that a company licence is needed. Mention it if 4C House or the client may be larger.

### 4. Three.js skills (CloudAI-X/threejs-skills, MIT, documentation only)
3D graphics in the browser.
- **Use when:** a 3D product turntable, 3D logo, depth or particle scenes, or a 3D version of the network background.
- **Not needed for** flat motion graphics.

### Combinations that work
- AI footage (Higgsfield) for the realistic shots plus a GSAP end card and overlays.
- lemo-opuscar film with a GSAP brand end card.
- Remotion template whose scenes use GSAP-style motion and the brand tokens.

## Step 2: Brand rules (always)

Read `brand/4C-House-Brand-Book.md` and follow it. In short:
- Ground `#0c0b0a` with the network background (cyan nodes, dashed links, pulses, faint grid, slow cyan and warm orbs).
- Cyan `#00d9ff` is the brand colour; crayon yellow `#ffc94d` for warm lines; Montserrat headlines, Inter body.
- Rainbow gradient only on "AI as a Service.".
- End card: network background, glowing 4C tile, neon "4C House", rainbow "AI as a Service.", service pills lighting up one by one, "Book your package", cyan 4chouse.com button. Elements arrive one after another.
- Label AI-generated footage; AI people are never shown as real customers; only approved claims; no other company's branding.
- **Every reel goes out with sound** (Kunal, 18 Nov 2026: reels with sound get more views). Make a track with `elevenlabs_music_v2_5`, mix it to about -14 LUFS with a short fade-out, and check it before posting. Food reels get a signature a cappella "Mmm" hum in a voice that suits the dish (the burger's baritone blues hum started the series); other reels get a short instrumental that fits the product. Keep busy sound effects out.
- Vertical 1080×1920 for reels unless told otherwise; keep text in the safe area.

## Step 2b: The motion-kit workflow (required for every code-built video)

Kunal asked on 26 Dec 2026 that every code-only animation goes through this. The kit is `templates/motion-kit/`; read its README before building.

1. **Shot sheet first.** Write `shot.json` with a "use: how" or "skip: why" decision for all 17 terms:
   - Motion: easing, overshoot, follow-through, parallax, whip pan, motion blur.
   - Look: textures, roughness map, normal map, ambient occlusion, key light, subsurface scattering, emission and bloom, planar reflection, volumetric light, depth of field, filmic tone.
   - Run `node templates/motion-kit/check.js <job>/shot.json`. It must pass before any full render, whichever toolkit builds the video (GSAP, Remotion, lemo-opuscar or Three.js).
2. **Block it in Blender** (any 3D shot, or any continuous camera move): `block.py` turns the shot sheet into a grey-box video plus the exact camera data. Show Kunal the grey version and agree the camera and timing before adding any look.
3. **Build the look** with `lib/look.js`, reading the camera from `blocking.json`. Never re-create the camera by hand.
4. **Polish the motion** with `lib/motion.js`. It also works for flat 2D and GSAP pages. Flat pieces skip the Blender step and most look terms, but never easing.
5. **Render, then run the Step 5 quality gates.**

**Talking to Kunal about it:** he is new to these words. Use the plain meaning with the term in brackets, e.g. "the lantern keeps swinging after it stops (follow-through)". Translate his plain requests into terms with the README table. In the plan, name only the 2 or 3 terms that carry the video, not all 17.

**Restraint:** deciding on a term doesn't mean using it. "Skip" with a good reason is a proper answer, and the camera rules in Step 5 still apply (whip pans only for reveals and punchlines).

## Step 3: Standard output specs (approved by Kunal, November 2026)

Kunal checked these on phones and approved them as the default. Use them unless he asks otherwise.
- **Delivery size:** vertical 9:16 at **540×960, 24 fps** (H.264, AAC, `-movflags +faststart`). This is the final file for Instagram Reels and TikTok, not just a draft. Do not upscale or regenerate at higher resolution unless asked.
- **AI talking shots:** Higgsfield `seedance_2_0_mini` at 480p with native audio, started from a 9:16 still made with `gpt_image_2_5` (quality medium, 2k). Write the exact dialogue in the prompt; for a second shot of the same person, pass the first shot's voice (extracted mp3) as `audio_references` so the voice matches. Check every line with speech-to-text and compare voice pitch between shots. Direct every talking beat with the performance checklist and beat template in `content/storytelling-playbook.md` section 9 (expression, gesture, speed and volume, pause, eye line).
- **Continuous camera moves** (orbits, one-take reveals, time-lapse transformations): Higgsfield `magi_2` (MAGI-2, Sand AI) with `start_image` and `end_image`.
  - It makes up to 30 s at 1080p in one take, for about 2.5 credits a second. Seedance 2.5 at 1080p is about 16 a second.
  - Write the beats into the prompt with timestamps, e.g. "0–4s front… 6–9s behind him, the setting transforms… 12–14s back to front". Set `generate_audio` false and add music separately.
  - It renders slowly: about 15 minutes for 14 s.
  - Proven on the Eid Al Etihad 55 sand-bottle orbit (2 Dec 2026). Kunal: "much better than the first one and smoother". It replaced a three-clip Seedance version whose dissolve joins weren't smooth enough.
  - Prefer one MAGI-2 take over stitching clips whenever the camera has to keep moving through a change.
- **Illustrated or story pieces:** `gpt_image_2_5` pages (medium, 2k) animated with GSAP in HTML, rendered frame by frame with Playwright and ffmpeg.
- **Sound:** a background score from `elevenlabs_music_v2_5` (instrumental), ducked under any voice with sidechain compression; voiceovers from ElevenLabs. Avoid busy sound effects: Kunal found them distracting. A single transition effect (such as a glitch) is fine.
- **End card:** built in HTML from the brand book (network background, 4C tile, neon 4C House, rainbow "AI as a Service.", service pills, "Book your package", 4chouse.com button), with a small "AI-generated" note.
- **Captions:** give an Instagram caption and a shorter TikTok caption, plus cover frame, AI label reminder, pinned comment and posting time.
- **Cost:** a typical 25–60 second reel costs about 15–35 Higgsfield credits. Give the estimate before generating.

## Founder avatar ("AI Kunal")

Approved by Kunal, November 2026. Use for every video or image of Kunal made with AI.
- **Character:** Higgsfield Soul 2.0 character "kunal chopra higgsfield", `soul_id` `c653428d-c48a-4c43-96a8-8094152529c5`, model `soul_2` (about 0.1 credit per still). Stills are the start frames for talking videos.
- **Approved reference looks** (Higgsfield image jobs): navy suit and burgundy tie in a walnut office `060fdbf9-7517-4ed9-835d-5127db8efd3c` (first choice); charcoal suit and navy tie with Dubai skyline `f6874aa3-7317-4c68-ae08-c9abe514ef52`; black hoodie in the cyan-lit studio `345df10f-6fcd-480b-92c3-39ee3a0a0346`; grey hoodie in a daylight office `04a41619-d27b-43f4-a93c-dd082d61aac4`.
- **Grooming:** clean-shaven by default; say "completely clean-shaven, no stubble" in every prompt. Stubble is acceptable only for casual weekend content.
- **Hair:** neatly styled, short on the sides, swept back on top with natural volume (as in the approved looks).
- **Clothes:** suit with shirt buttoned to the collar and a tie, or a plain hoodie (hood down; structured or zip-up preferred). Never an open-collar or unbuttoned shirt.
- **Framing:** seated at a desk, looking straight into the camera, framed from mid-chest up. Camera slightly above eye level, chin gently forward, soft light defining the jawline. Kunal is self-conscious about the chin, neck and under-jaw area: never use low angles, side profiles, or framings that emphasise that area.
- **Labelling:** every avatar video carries an "AI version of Kunal" label, and the platform's AI label is switched on.
- **Voice:** a clone of Kunal's own voice once his recording is uploaded; until then, don't present a stock voice as his.

## Step 4: Working style

- Show stills or a storyboard for approval before spending credits or long renders.
- Check frames yourself before delivering; report problems honestly.
- Give credit costs before generating.

## Step 5: Quality gates (added 1 Dec 2026)

These are adapted from huashu-art-motion (MIT) and claude-drawing-skill (MIT). The tools are in `tools/` (see `tools/README.md`).

### Before building: the six ways a motion video goes bad
Check the plan against all six, and again before delivery.
1. **Slideshow feel.** Every shot has the same camera move (always a slow push, or always a quick push) and the piece ends on a centred quote card.
   - Fix: vary the moves, and give each shot one main action.
2. **Copying a demo or template layout.**
   - Fix: learn the technique, then design the layout for this subject.
3. **No concrete object.** Ideas shown only as words and icons.
   - Fix: every shot-list line names a real thing and what it does. If you can't name one, don't make that shot yet.
4. **Dead background.** A plain or unchanging background with a small moving thing in the middle.
   - Fix: make the subject fill half the frame or more, and keep something alive in the background.
5. **Drawing what we have for real.** Code drawings of things we have real photos, screenshots or footage of.
   - Fix: show the real material full-frame; code only labels it and moves the camera.
6. **The obvious AI look.** Blue-purple gradients, deep purple starfields, neon cyan-violet glow, or a different art style in every shot.
   - Our cyan network background on near-black is the brand, not this. Still, don't add purple gradients to it.

### Camera: punctuation, not decoration
- Before each camera move, ask three things:
  - Where should the eye be right now?
  - Is this move a transition or an accent?
  - What did the previous shot do?
- Hold still while the picture moves by itself or while people read.
- Ease between things: a slow push to show a detail, a glide between items, a pull-out to close a section.
- Save fast pushes and whip pans for reveals and punchlines.
- After a push in, pull out or cut to another shot size. Never three push-ins in a row.
- Uniform slow pushes on every shot feel like PowerPoint; a quick push on every shot feels frantic. Vary them.

### Style
- One art style and one palette for the whole film, down to the last frame. People, animals and props are drawn in the same style.
- **Three-directions rule:** a new style or character take starts with three options with **different compositions**, not three colour swaps, for Kunal to pick from.
- **Deterministic renders:** seed every random choice, so re-rendering the same frame gives the same pixels.
- **Fix lists per style:** for each code-drawn style (crayon, carousel slides, motion shorts), keep a list of the failures we've actually seen, in `tools/README.md` or the style's notes. Use draw, look, fix for 2–4 rounds against it before showing Kunal.

### Before delivery
1. **Run `tools/film-gate/film_gate.py`** on the final MP4.
   - Red means it reads like a slideshow: add movement inside the shots before posting.
   - Amber means look at the flagged parts and say in the delivery note why they're fine.
   - Results from our first run (1 Dec 2026):

     | Video | Result |
     |---|---|
     | Sand bottle | Passed |
     | Content engine, villain, "seven points" | Amber (under 20 s, so warning only) |
     | Crayon landmarks v1 | Red |
     | Crayon landmarks v2 (camera glides along a mural) | Amber |
     | Bakery and abaya TikTok slideshows | Red (88% slow push or pull) |
2. **Independent review:** before showing Kunal, have a fresh agent that didn't build the film watch only the finished frames and list problems. Fix them or report them honestly.
3. **Write lessons back:** after each job, add what worked and any new failure to this skill or `content/storytelling-playbook.md`.

## Lessons: code-only demos (3 Dec 2026)
- **Rendering Three.js and GSAP pages:** Playwright with SwiftShader WebGL (`--use-gl=angle --use-angle=swiftshader`) renders frame by frame at about 3–4 frames a second at 540×960. Serve local files to the page with `page.route('http://local/**')` instead of a background web server. A canvas texture made from `file://` images is blocked as cross-origin.
- **3D page curl:** bend a 48×20 segment plane by integrating an angle along its width, with the free edge and the far corner leading. Pages that land on the same height as the base flicker (z-fighting), so give each one its own height. Use a shadow `normalBias` of about 0.03 to stop striping on curled pages.
- **Particles:** sample text from a 2D canvas into point targets, and move each particle with its own delay plus a swirl. A burst made by scaling the old shape outward gives a hard bow-tie; scatter in random directions instead. Keep the final text within about 80% of the frame width, because perspective clips the sides.
- **Kinetic typography failed the film gate at first** (73% uniform slow pushes, background barely changing). It passed after three changes: short punches when each number lands instead of long pushes; a real object on screen (12 content cards popping in for "12×"); and outline text scrolling slowly in the background. In GSAP, start each camera move with `tl.set` for every property, because overlapping `fromTo` tweens on the same element leave the camera off-frame when you seek.

## Lessons: code-drawn crayon and a talking particle face (7 Dec 2026)
- **Crayon drawn in code (no AI credits):**
  - Draw on near-black paper. Fill shapes with jittered, clipped hatch strokes.
  - Knock out a seeded speckle mask with `destination-out` to get wax grain.
  - Pre-draw 3 variants of every drawing and cycle them at 8 a second for the hand-drawn "boil".
  - To rotate Earth, scroll a continent strip inside a circle clip.
  - Clip any shading hatch to its shape; otherwise grey scribbles spill outside it.
- **Particle face from one photo:**
  - Sample points weighted by brightness and give each a depth from an ellipsoid bulge. Dark hair drops out, which reads as stylised.
  - Drive the jaw and lips from the voiceover's loudness envelope: 24 fps RMS, fast attack, slower release, and the jaw falling off below the chin.
  - Seeded blinks.
  - Neck and shoulder particles morph into real objects (calendar, chat, chart, URL) drawn on a 2D canvas and sampled with their colours.
  - It passed the film gate first time (43.8% fast motion).
- **Particle face v3 is now a template:** `templates/particle-face/` (README inside). One job folder and `./make.sh <job>` gives a finished reel. Use it for any talking particle face.
  - Rig the particles to a MediaPipe 478-point face mesh (barycentric coordinates in Delaunay triangles). The chin stays crisp and the jaw can't tear from the neck. Use MediaPipe's selfie_multiclass masks to split face, hair and body.
  - Use ordered (Bayer) dithering on a jittered grid, with contrast stretched inside each region. Random weighted sampling looked like TV static.
  - Draw hair as 6-dot strands along the structure-tensor direction.
  - Points outside the mesh take depth from nearby landmarks. An ellipsoid depth jump made a bright seam whenever the head tilted.
  - On a blink, move the iris landmarks with the lids and dim the eye triangles; otherwise a white slit shows.
  - At a 330 px face width the jaw needs about 0.36 world units of travel to read as speech.
- **Loudness:** after `loudnorm I=-14` on a music-only track, don't add the extra +1.5 dB and limiter: it came out at -11 LUFS. Use loudnorm alone.

## Lessons: perfume on wet stone, first full motion-kit film (27 Dec 2026)
- Job folder: `templates/motion-kit/jobs/perfume-wet-stone/`. Copy it for any bottle or product on stone.
- **See-through effects** (ripples, glints) must be pushed to `stage.fx`. Otherwise the shading and focus passes treat them as solid and cut a hard strip out of whatever is behind.
- **Labels on glass:** make the label material `transparent: true`, or the glass shows a second, shifted copy of it.
- **Liquid:** flatten the top of the liquid shape. A fully rounded block looks like a solid lump inside the bottle.
- **Motion blur** on a big fast object needs about 28 samples; 8 shows stacked copies. Use the high count only for those frames.
- **Logo on the end card:** use `icon-512.png`. `favicon.svg` loses its Montserrat font when loaded as an image.
- **Music:** `elevenlabs_music_v2_5` ignored second-by-second timing and returned near-silent stretches. Ask for a continuous 40 s piece, find its hits by measurement, and cut the best 15 s to the picture.
- **A cap or lid landing:** keep the bounce tiny (about 0.01 units) and finished within 0.2 s. A bigger bounce shows the neck again and reads as floating.
- **Reviews:** two independent reviews caught faults the maker missed (missing pump tube, ladder-shaped reflections). Always run the second one after fixes.

## Lessons: talking face made of 0s and 1s (27 Dec 2026)
- **Method:** render a 3D head tiny in Three.js (one small block of pixels per character cell), read the brightness back, and draw a 0 or 1 per cell from a pre-drawn digit sheet. Head: ICT FaceKit light (MIT), which has ready-made mouth, brow and eye shapes.
- **Size:** deliver at 1080×1920. The digits blur at the usual 540×960.
- **Shadow side:** give every skin cell a faint minimum digit. Skipping dark cells leaves ragged holes that look like a torn jaw.
- **Teeth:** keep them flat and dim. Lit normally, they turn into a single bright fang when the head is turned.
- **Head follows the camera:** let it reach about 74% of the camera angle, late, with the eyes arriving first. At 90% the camera move becomes invisible, because the face always looks front-on.
- **Captions:** show the whole phrase dimmed and light each word as it is spoken. Words appearing in empty slots look off-centre.
- **Free voice:** Kokoro TTS with a code-written score works when no credits should be spent. Check every line by transcription.
- **Colours:** Kunal wants the face in cyan only, but the moving rainbow lettering kept on the end card, on "Your content engine." as on the website.

## Lessons: neon race, a long 3D ride in code (28 Dec 2026)
- **Template:** `templates/motion-kit/jobs/neon-race/` (README inside). Gate words, colours and end-card text are in `config.json`; a different logo needs its own tracing.
- **Ending on the logo:** trace the real logo file into outlines and a distance map, then build the track deck from that. A thin road that only "spells" 4C looked wrong and incomplete to Kunal. An intricate multi-level interchange around it, with the edges lighting up behind the bikes, is what he asked for.
- **Logo handover:** end the camera exactly where the lit letters overlap the logo tile, dissolve to the tile, then shrink it to its end-card place.
- **Motion blur in one extra pass:** smear each pixel along its path using the depth buffer and the camera at shutter open and close. It is far cheaper than averaging many renders, which showed stripes. Draw the hero objects and any words sharp on top afterwards.
- **Reflections:** give each hero object an environment map tinted with its own colour. One shared map made the cyan bike look orange.
- **Fly-through objects:** hide a gate as soon as the camera has passed it. When the camera pulled back through one, it made a one-frame white flash that contact sheets missed. Scan every frame against its neighbours before delivery.
- **Low chase cameras:** keep the lens above light trails, or the trail turns into a flat wedge across the sky.
- **Where two roads split:** start the second road while it still lies exactly on the first, and hide edge lines inside the overlap. Starting it at the fork leaves square-cut ends.
- **Music in code:** put the gates on bar lines (160 bpm, 1.5 s a bar) so every hit lands on the beat.
- **Result:** Kunal called it "perfect", and said the music made it better than he imagined. A code-written score with a hit on each beat of the story is a proven free option for fast, instrumental reels.
