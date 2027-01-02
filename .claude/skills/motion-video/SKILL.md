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

## Step 4b: AI film rules (approved by Kunal, 2 Jan 2027)

For every film made from AI stills and clips (Higgsfield or similar). These rules came from comparing our process with a published 7-step anime-film workflow, plus what went wrong on the Moon Berries bedtime episode.

1. **Start and end frame for every clip; one clip's end frame is the next clip's start frame.**
   - Use this for any film where shots should flow into each other without visible jumps.
   - Give each clip four lines: START FRAME (second 0), END FRAME (last second), MOVE (the one camera move plus the one action), SOUND.
   - This needs a model that takes an end image: `magi_2` (`start_image` plus `end_image`). Kling may also work. `seedance_2_0_mini` takes a start image only.
   - Extra stills are cheap (about 0.75 credits each, against about 5 for a 10 s clip), so plan on two stills per clip.
   - Only use start-only clips joined with dissolves when the cuts are meant to be separate shots. Dissolves between close-ups of faces layer one face over another (ghost faces in Moon Berries): prefer a short dip through dark (`xfade=fadeblack`) or a hard cut.
2. **The style lock goes in the shot sheet, with a banned list.** Before any frame is made, write one short paragraph that is pasted into every image and motion prompt:
   - each character: age, hair, clothes with colours, one mark or object they always have;
   - 5 palette colours (hex) and where each is used;
   - line or texture, grain, **one main light direction**, one glow colour;
   - the 3 lens looks the film may use;
   - a **banned list**. Start from: extra fingers, new clothes, modern objects, logos, blur, **text on anything that moves**.
   - **Text rule:** names on clothes, signs and labels get garbled in animation (Frankie's top read "KABIR" in Moon Berries). Keep text off characters in animated shots. Add names and labels as a graphic afterwards, or keep that shot a still.
3. **Score and limit retries.**
   - **Frames:** after each still, score 1 to 5 on: same face, same clothes and colours, hands right, light from the agreed side, no stray text or logo. Remake anything below 4, at most 3 tries per frame. Keep a table (frame, tries, final score), and show Kunal the weakest five alongside the full set.
   - **Creator videos, "Real location, AI shoot" (approved method, 2 Jan 2027):** Muse Video 2, 20 s, 9:16. Give only the creator's face crop as reference and describe the whole place in the prompt (method A; a pasted-in composite looked like a person on a frozen photo). Start the person mid-work, give them one action with a visible result, keep one or two things moving in the background, end on a relaxed smile and nod, then back to work. No winks (they look fake). Say "can make me from a single photo of your business" unless the location really is the client's.
   - **Background people and props (Kunal's notes, 2 Jan 2027):** never ask for someone to walk *across* behind the creator (the board carrier vanished into a wall); keep background people working in one place (on a ladder, at a far counter). Count hands in the opening seconds when the creator holds two things (a third hand held the tape measure). Food must sit in a covered glass display or freezer, never open to the air.
   - **To remove something from a Muse take, extend instead of edit (2 Jan 2027):** `video_edit` with "remove the man carrying the board" kept him in and added a stutter (17 credits wasted). Trimming before the fault and running `video_extend` from the clean frame worked first time. Edit jobs also ran about 35 minutes.
   - **Check every Muse take for hidden cuts:** Muse sometimes cuts mid-take even when told not to (the perfume take jumped at 7.6 s and changed the room). Scan a 4-fps strip before finishing. Fix by trimming before the cut and using `video_extend` from there (the extension continues the last frame seamlessly), not by regenerating.
   - **Zoom check before sending any frame with a person in it** (Kunal caught a creator with no feet, 2 Jan 2027): crop and look at the face, both hands and both feet at full size. Feet must have shoes, a contact shadow and a floor reflection that matches. When placing a person into a client's location photo, write "full body, boots planted flat, contact shadow under each foot" into the prompt.
   - **Clips:** check each clip for face changes, extra limbs, flicker and people moving backwards. If a clip fails, change the **motion prompt, not the frames**, and rerun it, at most 2 reruns. **After 3 clips fail in a row, stop and report to Kunal** before spending more.
   - Keep a running list of clips done and waiting.
4. **One action per clip, and motion prompts of 40 words or fewer:** who moves, how fast, the one camera move, what the wind and light do. Never two actions in one clip.
5. **Sound.**
   - One music track, low under everything. It may build at the turning point.
   - **Drop to silence for about 2 seconds before the final image**, then let the final image land. Skip this for bedtime films, where the music simply fades.
   - Real-world sounds (steps, wind, cloth, fire) are never louder than the music.
   - In story films, spoken lines go in about 3 scenes only, 8 words or fewer each.
6. **One job, two deliverables (client films).** Export the 16:9 master, plus a 9:16 cut of its best 30 seconds for Reels and TikTok, with a 3 s title at the start and a 2 s end card. Offer the cut-down as standard in Orbit and Warp Speed packages.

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

## Lessons: grey-placeholder animatics (30 Dec 2026)
- **Code animatic first, credits later.** Reels 1 (manifesto montage) and 6 (one photo → campaign) were built as code animatics in `templates/motion-kit/jobs/manifesto-slop/` and `jobs/one-photo-perfume/`, with the shared end card in `jobs/shared/endcard.js`. Every placeholder names the real still it stands for (subject, shot size, action, grade), so the AI stills can be prompted straight from it.
- **Film gate on placeholders:** a hard-cut montage of slowly drifting placeholders failed red (1.6% fast in-shot motion, empty black gaps of 0.42 s). It went to amber after two changes: no empty black frames (every black card carries words), and one quick in-shot action per shot that stands in for the real action (a light sweep crossing the frame, the subject entering with overshoot, or a 0.28 s snap zoom). Hard cuts don't count as motion.
- **Captions over busy macro shots** (a label full of text) need a dark backing pill, or they collide with the printed words.
- **Stills into the animatic (30 Dec 2026):** put each AI still in `jobs/<job>/stills/<shot>.jpg` (720×1280) and draw it in place of the placeholder with the same camera move and in-shot action. Both reels passed the film gate with stills in (20.2% and 12.4%). Don't zoom a still past about 3×: it goes soft. Match-cut to a macro still instead. A soft-light warm fill plus a `lighten` near-black fill gives one shared 70s grade.
- **What "slop" means now (Kunal, 30 Dec 2026):** six fingers are a dated example because models have improved. Show the problems people notice today: exaggerated emotion, jerky body movement, unnatural steam and dust, products out of proportion, and inconsistent accents. The answer is direction. Play slop shots stuttered at 6 fps so the jerkiness reads.
- **Captions on bright stills** (sand, terracotta, sunlight) need the dark backing pill. A text shadow alone is not enough.
- **Hybrid stills and clips edit (30 Dec 2026), the cheapest route to a finished reel.** Reel 1 cost 35 credits for 7 Seedance 2.0 mini clips at 720p, 5 credits each. The other 21 shots stayed AI stills with camera moves. Reel 6 was one MAGI-2 take, 19 s, 47.5 credits; MAGI only renders at 1080p, so scale it down. Kunal approved 720p as enough for any phone (no 1080p needed).
  - Extract clip frames trimmed and speed-ramped with ffmpeg (`-ss`, `setpts=PTS/speed`, `fps=24`) into `jobs/<job>/clips/<shot>/NNN.jpg`, and keep them gitignored. Make `render(t)` async and await the frame. render.js waits for the promise.
  - ffmpeg rejects `-ss .5`; write `0.5`.
  - MAGI-2 followed a seven-beat timestamped prompt (studio, label macro, terracotta, wet stone, bottle field, cap flare, dune) with the label correct in every beat. Speed it to 1.12× to fit the music.
  - For the final, swap the animatic labels for an "AI-GENERATED" tag, and change the end card `foot` from "Animatic by…".
  - Duck the music to about 0.28 under any spoken line, then run loudnorm to -14 LUFS.
- **Swiss-grid code reels (reels 9 and 10, 30 Dec 2026):** the first renders were amber with 0.0% fast motion: words landing in place and slide transitions don't count. They passed (18.9% and 10.8%) after two changes: a 0.45 s camera punch (+7% scale) on every key landing (headline, counters, plan names, prices), and huge outline text scrolling behind at 260 px/s. Use real post stills for tiles. Take plan wording verbatim from index.html, and put "Prices exclude VAT" on any price reel.
- **One-photo campaign, second run (reel 7 SAHAR cup, 31 Dec 2026):** the reel 6 recipe works as a template. Make one hero still, generate six scene stills from it (role `image` = the hero's job id), then one 19 s MAGI-2 take from the hero (start) to the last scene (end), with second-by-second beats in the prompt. It hit every beat on the first try, with no cup drift: gate 32.3%. Copy `film.html` from the last job and swap the logo and caption times; play the take at 1.12× and the beat times divide by 1.12. Total about 57 credits.
- **Kunal's camera preference (31 Dec 2026, reel 3 animatic):** he doesn't like camera punches, shake or jerks at scene changes. Don't add punch-ins or shake to pass the film gate. Get motion from real movement inside the shot (the MAGI or clip footage, a subject moving, a smooth glide), and join scenes with smooth cuts, match moves or short dips to black. If a code-only piece comes out amber without punches, say so and leave it amber rather than adding shake.
- **Concept film with a receipt (reel 3 NAYRA, 31 Dec 2026):** one 20 s MAGI-2 take (dawn bottle to night courtyard) played at 1.2×, with two Seedance mini close-ups (5 credits each) cut in with 0.2 s crossfades. It passed at 9.7% with no punches. The gate blocks any near-black gap over about 0.3 s, so a dip to black must have the next words arriving within 0.05–0.1 s. Get the product's true size into the prompt ("100 ml, about palm height, smaller than her hand"). Kunal spotted an oversized bottle in the first courtyard still. Offer three bottle designs before building a fictional product. Total about 72 credits including the redesign.
- **Cutting inserts into a one-take (reel 3 fix, 31 Dec 2026):** Kunal caught two repeated sequences. A close-up was cut in after the next subject had already appeared in the take, so the take seemed to restart. Before placing inserts, step through the take's frames (every 6 frames) and note when each subject enters and leaves. Cut out before the next subject appears, and come back in after the previous one has left. MAGI-2 also enlarged the product as the camera pushed in, so end the take before the product's close-up and finish on a separate clip made from a true-scale still. If a clip later turns a face to camera, use only the clean part, slowed with `minterpolate` (2.2 s became 4.9 s, smoothly).

## Lessons: multi-clip concept film, DAW Café (reel 4, 31 Dec 2026)
- Make two brand stills first (storefront and product with the logo), then pass them as image references for every other shot: the logo stayed identical across 8 stills and 7 Seedance mini clips.
- The code animatic stayed red on the gate without punches (Kunal's no-shake rule); the real clips' own motion (pours, a hand placing food, a cyclist) passed it at 12.3%. A red animatic is fine as a planning preview if the note says so.
- Pick each clip's in-point from a contact sheet: actions such as a hand placing a plate happen in the first 1.5 s, so start those clips at 0.

## Lessons: 3D code film with all look terms, New Year CCTV robots (31 Dec 2026)
- `lib/look.js` now exports `maps()`, so a job can draw its own texture sets (robot panels, brushed joints, plywood) with colour, height and roughness; the normal map comes from the height.
- Bloom catches any white surface above 1.0 after ACES: with white robots keep `opt.bloom` near .3, exposure near .8 and the shells off-white (#d4d1cb). Make only the eyes very bright (emissive 9 for red) so they alone glow.
- A CCTV look on top of Three.js: copy the WebGL canvas to 2D and grade per pixel (desaturate to green-grey but keep strong reds, a contrast curve, scanlines every 3rd line, seeded grain), then a vignette and the timestamp. Red text and eyes then pop against a grey picture.
- A fixed CCTV camera with a smooth PTZ zoom (fov 60 to 26 onto the subject) plus real actions (walk, wave, a board falling with a bounce, heads snapping round) passed the film gate at 11.9% with no camera shake.
- When a music track has no silence where the edit cuts to black, cut it in the mix with one `volume` expression; chained `afade=out` then `afade=in` leaves the rest silent.

## Lessons: phone-filmed screen composite (31 Dec 2026, New Year guard version)
- **Screen-in-scene for free:** generate one still with a pure chroma-green screen (about 0.75 credits), then composite the code film onto it in Python/OpenCV (`templates/motion-kit/jobs/newyear-guard/phone.py`). Find the corners by fitting a line to each edge of the green mask and intersecting them; the extreme-point method is off by tens of pixels on a tilted screen.
- **Render the screen content at the screen's shape.** `cctv.html?land=1` with `SIZE=960x600` in `render.js` gives a landscape feed; scale the field of view by about 0.62 so the wide shot covers the same width.
- **What sells it:** the screen's average colour lights the keyboard (red eyes tint it red, NO SIGNAL darkens the room), a lamp glare that slides against the camera drift, faint moiré bands, autofocus hunt at the start, and auto exposure lifting gain and noise when the screen goes black. The phone move is smoothstep between framing keys plus slow layered sine drift: no shake, as Kunal prefers.
- **Keep the whole screen in frame on push-ins:** the closest framing should be about 10% wider than the screen.
- **ElevenLabs voices:** eleven_v4 tags ([whispers], [shouting], [laughs nervously], [trembling voice]) work for panicked reactions. The elevenlabsusercontent.com download host is blocked here; the `fallback_download_url` on storage.googleapis.com works. Cut lines into pieces with atrim and place each on the on-screen event; phone-mic EQ (highpass 160, lowpass 6500) and a short echo, more echo and less level for the voice calling from further away.
- **Sparse speech under-reads in one loudnorm pass** (-16.7 LUFS). Use two passes (measure, then linear=true) to land on -14.
- Film gate: passed at 22.4%, with an amber note for push-ins; each push is followed by an ease back, so it is fine.
- **Realistic upgrade (same day):** five 16:9 Higgsfield stills referencing the approved robot design (seedream picked by auto, about 0.75 each), six seedance_2_0_mini 5 s clips (5 credits each), and an elevenlabs_music_v2_5 suspense bed (it came back 53 s long and ignored the requested stop, so cut it in the mix at the blackout). `screen_ai.py` cuts the clips, applies the CCTV grade (keeps reds) and draws the overlays in code so the AI never writes the timestamp. `phone.py` takes camera keys from `cam.json` (CAMK env).
- **Big readable sign:** ask for the board "about twice the width of its shoulders, held at chest height just below its face" and give the earlier board still as a reference; the lettering came out clean. In video, the robot then lifted the board over its own face after 2.5 s, so trim clip in/out points from a 2 fps contact sheet.
- Sparse speech plus a quiet bed reads -15 LUFS after linear loudnorm (peak-limited); a +1.1 dB step into alimiter (limit 0.84) lands on -14.
- **Continuity fix (Kunal's idea): a multi-camera NVR screen.** Separate AI clips put the hero in different places and two clips from one start still don't line up at the cut. A "1+5" security-software layout (`screen_nvr.py`) solves it: the main view switches CAM 01/02/03 so each angle is a different camera, and a hand-placed tracking box tagged "MOTION · UNIT 04" keeps the eye on the same robot. Frame-difference motion boxes were too jittery (they lock onto the hand or the falling board), so place boxes from a gridded frame sheet. For the board, play the lift then the same clip reversed back to the start frame, then the drop clip that starts from that same frame: no jump.
- **Inset cameras for almost nothing:** four zone stills plus "same image, but every robot looks at the camera with red eyes" edits (about 6 credits) flip in a cascade with a 1-frame noise glitch at the turn; one dead feed reads NO SIGNAL. The main view is smaller in this layout, so push the phone in on it for the heart and the board.
- **Yellow subtitles** go on the phone layer (Inter Bold 26 px, black 3 px stroke, about 200 px above the bottom), timed from ElevenLabs word timestamps.
- **Ghost motion (Kunal, 1 Jan 2027):** reel 1's karak clip had a spoon stirring itself with no hand, and Kunal spotted it as unconvincing after posting. Before accepting any AI clip, check that every moving object has a cause (a hand, wind, gravity). If it doesn't, use the still with a slow camera move instead, or regenerate with the hand in frame.
