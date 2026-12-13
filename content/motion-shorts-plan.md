# Motion shorts: 8–15 s animated reels for Instagram and TikTok (plan, nothing built)

**Why:** these are cheap, quick and on-brand, and they leave nothing that can look like AI slop. There are no AI people or AI footage, only designed type and graphics. They fill the "bold-message loops", "practical tips" and "build in public" share of the pipeline (`pipeline.md`).

## Toolkit (motion-video skill check)
| Toolkit | Use? | Why |
|---|---|---|
| **GSAP** | Use (default) | HTML frames animated with GSAP, rendered with Playwright and ffmpeg. Exact text, brand colours and fonts. |
| **Remotion** | Use later | Once a format works, turn it into a template for batches (e.g. one villain per week). Licence: free while 4C House has 3 people or fewer. |
| **lemo-opuscar** | Use for part | Only for an illustrated explainer style, if wanted. |
| **Three.js** | Not needed | Not needed for flat graphics. |

**Cost:** close to zero. No video credits. About 2 Higgsfield credits for each 10–15 s music track.

## Format rules
- 540×960, 24 fps, sound on, with an instrumental track (no hums or human voices).
- **Hook on screen in the first second.** No logo intro.
- One idea per reel. Text big enough to read without pausing, in the safe area.
- Where possible, the last frame flows back into the first (loops boost rewatch).
- A 2 s end card (network background, 4C tile, "Your content engine.", 4chouse.com), plus "Made by 4C House".
- No numbers or claims we can't back up.

## Series ideas
1. **Villain of the week** (10 s). A villain name slams in (The Ghost Lead, The Empty Feed, The Shoot Bill, The Vanishing Freelancer…), then its one-line pain, then the one-line 4C fix. Pairs with the week 2 talking-head skits.
2. **Spot the slop** (12 s). "5 signs an ad is AI slop", with an animated checklist ticking off: melting hands, plastic skin, floating hair, gibberish text, no purpose. Ends with "AI content, without the slop." It teaches, and it positions us.
3. **Shoot day vs content engine** (10 s). A split screen. On the left a shoot day: book a studio, hire a crew, wait for edits. On the right, 4C: brief on Monday, posts all week. Qualitative only, no prices.
4. **Before → after fix** (8 s). Build in public: our own v1 next to v2 with a wipe (e.g. the salon hair flip → natural sway; the croissant cheese ooze → real layers). Caption: "We caught this. That's the job."
5. **One-liners** (6–8 s loops). Bold type on the network background:
   - "Your competitors post daily. You post when you remember."
   - "No shoot day. Every week."
   - "Your nephew has exams."
6. **WhatsApp at 11:47pm** (12 s). An animated chat where an enquiry arrives late at night. *Only once the WhatsApp assistant is live*, so the demo is real.

## Suggested start
- Build 1 sample each of formats 1, 2 and 5 for Kunal's approval.
- Then make a week's set (3–4 reels) and template the winners in Remotion.

## Built
### 1. "Your content engine": services promo (30 Nov, waiting for Kunal)
- **Length and size:** 15 s, 1080×1920, 24 fps.
- **How it's made:** GSAP in HTML, rendered frame by frame with Playwright, with the network background drawn on a canvas.
- **Sequence:**
  1. Hook: "Posting every week? Without a team?"
  2. 4C tile and "Meet / Your content engine." in the rainbow.
  3. The 5 services from the website, appearing one by one with their one-liners.
  4. "Plus, at no extra cost:" with 4 perk pills.
  5. End card: "AI content, without the slop." / "Book a free content call." / 4CHOUSE.COM.
- **Music:** 48b8b40a (minimal electronic).
- **Cost:** about 2 credits.
- **Build:** scratchpad/motion/engine (mk.py, rend.js)
- **Posted** on Instagram as a Reel on 30 Nov at 7.57pm Dubai: https://www.instagram.com/reel/DgXxxfUgzb4/ (video media 0070d400)

### 2. Villain of the week #1: "The Empty Feed" (30 Nov, waiting for Kunal)
- **Length and size:** 14 s, 1080×1920.
- **Sequence:**
  1. "⚠ VILLAIN OF THE WEEK / THE EMPTY FEED." slams in and shakes.
  2. A mock profile, @yourbusiness, shows three greyed posts from August. "Last post: August. Customers think you closed."
  3. "Its weakness?"
  4. "Your content engine." The grid fills with fresh posts and the counter changes to "9 posts · posted today". The tiles are our AI examples for fictional brands, and are labelled as such.
  5. End card: "Defeat the villain. Book a free content call."
- **Music:** villain sting 0edf603a for the first 6.7 s. That track went silent after 6 s, so the second half reuses the engine track 48b8b40a.
- **Build:** scratchpad/motion/villain (villain.html, rend.js)

### Villain of the week #2: "The Shoot Bill" (13 Dec, posted)
- **Length and size:** 14 s, 1080×1920, 24 fps, same format and timings as #1.
- **Sequence:**
  1. "▲ VILLAIN OF THE WEEK / THE SHOOT BILL." slams in and shakes.
  2. An invoice slides in: "Photoshoot · 1 day". Studio hire, photographer, lighting crew, stylist and make-up, models and retouching tick in. The amounts are blacked out, so no prices are claimed. The invoice swells and a "DUE TODAY" stamp lands.
  3. A month calendar: week 1 fills with seven near-identical crops from one shoot. "One shoot day. One week of posts. Then nothing." The empty weeks flash red.
  4. "Its weakness?"
  5. "Your content engine." The other 21 days fill with varied posts and the counter goes 7 → 28. Tiles are labelled as AI examples for fictional brands.
  6. End card: 4C tile, 4C House, "AI content, without the slop.", "Defeat the villain. Book your package.", 4CHOUSE.COM, "AI-generated · Made by 4C House".
- **Music:** episode 1's audio reused (sting, then engine track), -15 LUFS. No credits spent.
- **Video:** Higgsfield media 9f1df6f1-2176-4454-864e-2dfd51b18bb9. **Build:** `templates/villain-of-the-week/`.
- **Posted** on Instagram as a Reel on 13 Dec at about 3pm Dubai: https://www.instagram.com/reel/Dg4sV9qIZag/ . TikTok form sent to Kunal (expires 4.44pm Dubai).
- **Checks:** frames checked by eye; the stamp was moved onto the invoice and given a paper fill after it clashed with the red total bar. `tools/film-gate` isn't in the repo, so the film gate wasn't run.

### 3. Eid Al Etihad 55: "Belonging in Unity" greeting (1 Dec, waiting for Kunal; to post 2 Dec at 9am)
- **Length and size:** 18 s, 1080×1920.
- **Sequence:**
  1. Seven coloured points (one per emirate) gather into a connected seven-point star, with a light pulse travelling around it.
  2. "55" with a four-colour flag bar and "EID AL ETIHAD · 2 DECEMBER".
  3. "Belonging in Unity." with the Arabic "الانتماء في الاتحاد".
  4. "Happy 55th Eid Al Etihad", the Arabic "عيد اتحاد سعيد", "From all of us at 4C House" and the 4C tile.
- **What's left out:** no official logo, no emblem, no images of the rulers, and no anthem.
- **Music:** ffc8dbd6 (original oud and strings). The quiet intro is boosted and the swell lands on the "55". The first track, 00210216, opened with 5 s of silence and was not used.
- **Arabic:** a native speaker must check it before posting.
- **Build:** scratchpad/motion/nd55

### 4. Eid Al Etihad 55: crayon landmarks (Kunal's concept, 1 Dec; waiting for approval)
- **Length and size:** 24 s, 1080×1920. Background is sand-beige paper grain, drawn in the UAE flag colours as crayon.
- **Sequence:**
  1. Four crayon lines (red, green, white, black) sweep across the sand and tangle into a scribble.
  2. Seven landmarks draw themselves stroke by stroke, each with a handwritten label: Burj Khalifa, Sheikh Zayed Grand Mosque, Museum of the Future, Dubai Frame, Louvre Abu Dhabi, Sheikh Zayed Bridge, Central Souq (Sharjah).
  3. Father and son salute the flag. The flag is drawn in code so it's accurate.
  4. "Belonging in Unity." with the Arabic "الانتماء في الاتحاد".
  5. "Happy 55th Eid Al Etihad", the Arabic "عيد اتحاد سعيد", and 4C House.
- **Line art (gpt_image_2_5):**

  | Drawing | Job |
  |---|---|
  | Burj Khalifa | bc8cd9b2 |
  | Sheikh Zayed Grand Mosque | 0f634474 |
  | Museum of the Future | bed700b3 |
  | Dubai Frame | 8d930c99 |
  | Louvre Abu Dhabi | 40e9dbc9 |
  | Sheikh Zayed Bridge | 2421bc44 |
  | Central Souq | 8eb3405b |
  | Father and son | d2fd53ed |

- **Music:** 47dbd6d1.
- **How it's drawn:** a Python renderer computes a drawing order along each stroke (a breadth-first walk over the ink pixels, bottom first).
- **Build:** scratchpad/motion/crayon (prep.py, render.py)
- **Cost:** about 12 credits in all.
- **v2 (1 Dec, waiting for Kunal):** the same art and music, re-rendered with claude-drawing-skill's wax-crayon model (paper tooth, specked strokes, crayon-filled flag). The camera now glides along a mural from landmark to landmark with a slow push while each one draws. It closes with a push in on the salute, then pulls back for the text.
  - film_gate result: v1 red (0.7% motion), v2 amber (3.9%).
  - No extra credits.
  - Build: scratchpad/motion/crayon/render2.py, saved in the repo as `.claude/skills/motion-video/tools/crayon/example_eid55_render.py`.
  - The line art is AI-made (gpt_image_2_5), so the caption carries the AI note.

### 5. Eid Al Etihad 55: sand bottle (Kunal's concept, 1 Dec; stills done, waiting for go-ahead on video at 480p)
- **Stills (gpt_image_2_5):**
  - young man in the souq: 8ee68bfa (first take 1e100ccc had a different bottle shape)
  - finished design: 84a3843b
  - half-filled bottle in the souq: bbf76ebb
  - finished bottle in the mall: 20a68b24
  - same man about 30 years older in the mall: b9247cf9
- **Planned shots** (seedance_2_5, 480p, about 20 s, about 60–80 credits):
  1. Young man pouring. Start frame 8ee68bfa.
  2. Camera orbits the bottle while it fills as a time-lapse and the souq turns into the mall. Start bbf76ebb, end 20a68b24.
  3. The older man finishes the top and looks at it proudly. Start b9247cf9.
  4. Push-in on the finished bottle. Start 20a68b24.
- **End card:** typed in HTML: "Wishing continued success to the citizens and residents of the UAE. Happy 55th Eid Al Etihad." with Arabic.

- **Built (1 Dec):** 22.4 s at 1080×1920. The four seedance_2_5 shots at 480p, upscaled:
  - shot 1: cb6b20b2
  - shot 2: ee665f9e, an orbit and time-lapse from the souq to the mall
  - shot 3: 2154d91c
  - shot 4: 1f4a1fcf
- **Background flags:** removed from the mall stills: new mall still b05ad386, older man 01299f4d.
- **Music:** f360bb57.
- **End card:** in HTML, set below the sand picture. The AI label shows throughout.
- **Cost:** about 60 credits of video, plus about 10 for stills and 2 for music.
- Waiting for Kunal's approval.
- **Kunal's note on that cut (2 Dec):** the bottle took over as the hero. The bottle-only fill shot works as a standalone greeting, but the film should be one camera revolution around the man.

### 5b. Sand bottle: single revolution (2 Dec, waiting for Kunal)
- **The idea:** the camera starts on the young man (about 20) pouring sand in the old souq and circles him once. While it's behind him, his face and the bottle are hidden and the souq becomes a modern mall. When it comes back to the front he's about 75, holding up the finished design. That's the reveal.
- **Stills (gpt_image_2_5):**
  - back view in the souq: 8560eaa6
  - back view in the mall: d7385cd3
  - the man at 75 with the finished bottle: d4c441ba
  - the start frame is the young man, 8ee68bfa
- **Clips (seedance_2_5, 480p, start and end frames; all first takes):**
  - A: front to back in the souq, 5 s, 8e04d7a8
  - B: behind him while the souq becomes the mall, 4 s, 3d80c9ce
  - C: back round to the front, 75 years old, 5 s, 048ff789
- **Joins:** both are 0.25 s dissolves on the back views. Clip B is gently re-scaled at its start (×1.09, easing out over 2.2 s) so it matches the end of A.
- **Reveal:** a 5 s ease-out push in on the bottle and his face. The end card fades in 1.8 s into it. The "AI-generated · 4C House" label shows throughout.
- **Length:** 18.85 s at 1080×1920. Music f360bb57, mixed to −14 LUFS. Passes film_gate.
- **Cost:** about 8 credits for stills plus about 42 for video.
- **Build:** scratchpad/motion/sand/orbit (build.sh)
- **Spin-off:** the earlier bottle-only fill shot (ee665f9e) plus the push in (1f4a1fcf) can be cut as a separate short greeting.

### Posted: Eid Al Etihad 55 sand bottle (2 Dec 2026, 2.56am Dubai)
- **Kunal's team chose the original timelapse cut (5).** The score is a new festive oud track, e99eb3a4 (elevenlabs_music_v2_5, mixed to −14 LUFS). The alternative oud track was 61969f9d. Video media: 0ba8667f.
- **Instagram Reel:** https://www.instagram.com/reel/DgbGlgazOq_/
- **TikTok:** the form is ready for Kunal (session 6a71d4b6, expires 4.56am Dubai), marked as AI-made.
- **Caption:** "Happy 55th Eid Al Etihad 🇦🇪 عيد اتحاد سعيد … This film was made with AI by 4C House." Hashtags: #EidAlEtihad #EidAlEtihad55 #UAENationalDay #BelongingInUnity #UAE #Dubai #4CHouse
- **LinkedIn (2 Dec, about 3.50am Dubai):** posted as a native video on Kunal's profile through LinkedIn's video API (video urn:li:video:D4D10AQE-cxlLBtm6-w, processing complete).
  - The create call succeeded, but LinkedIn doesn't return the post link to this connection, so Kunal needs to check his profile.
  - Text: the Instagram caption plus "That is how this country was built. Patiently, layer by layer, by people who stayed with their craft."
  - **How to post video to LinkedIn:** the Composio post tool only takes images, so call the API directly through `proxy_execute` in the workbench:
    1. `POST /rest/videos?action=initializeUpload`
    2. Upload each part to its upload URL
    3. `POST /rest/videos?action=finalizeUpload` with the part ETags
    4. `POST /rest/posts` with `content.media.id`

### 5c. Sand bottle: single revolution on MAGI-2 (2 Dec, waiting for Kunal's team)
- **Why it was redone:** Kunal's team didn't use the three-clip Seedance version (5b) because the joins weren't smooth enough.
- **The take:** MAGI-2 (`magi_2` on Higgsfield, Sand AI) made the whole 360° orbit as one continuous 14 s take at 1080p, with no joins, on the first take. Job 6667c842.
  - First frame: the young man, 8ee68bfa. Last frame: the man at 75, d4c441ba. Seed 55.
  - The prompt sets the timing: front 0–4 s, side 4–6 s, behind him while the souq becomes the mall 6–9 s, other side 9–12 s, front with the bottle raised 12–14 s.
- **The time-lapse:** the souq passes through an evening heritage courtyard into the glass mall while his back fills the frame.
- **Finishing:** a 5 s push in on the bottle, the HTML end card, the AI label throughout, and the festive oud track e99eb3a4. 19.2 s in all. Passes film_gate.
- **Cost:** about 35 credits (MAGI-2 at 1080p is about 2.5 credits a second; Seedance 2.5 at 1080p is about 16 a second).
- **Build:** scratchpad/motion/sand/magi
- **Model note:** for one-take camera moves with first and last frames, MAGI-2 beat our three-clip Seedance approach on this test. It's slower to render, about 15 minutes for 14 s.


## UGC promo 1: parkour "Saved my life" (approved 2 Dec 2026)
- Final: 24.6 s, 540x960, 24 fps, -14 LUFS, film gate passed. Build: `scratchpad/ugc/parkour/` (build4.sh, final mix in chat).
- Shots (all MAGI-2, 1080p, native audio): ledge insert 1112e90d (4 s), first jump and roll e50ec79e (5 s), gust and sheet accident on pastel terraces 646f55d9 (6 s), floor struggle and 4C reveal 71576975 (7 s), sigh close-up 6f6db84e (5 s).
- Stills: gpt_image_2_5 medium, runner reference eb9a6a6e; 4C icon uploaded as logo reference (b3ce6ac3) printed cleanly on the shirt.
- Speed ramps with ffmpeg minterpolate (mci) at 0.4x on the jump and the mid-air surprise; clean on these shots.
- Music: elevenlabs_music_v2_5 action track, cut hard on the fall, back on the end card.
- End card: new HTML card from the brand book with "Book your package" (`scratchpad/ugc/endcard/end.html`).
- Cost: about 100 Higgsfield credits including three rounds of revisions; about 40 ElevenLabs credits for one speech check.
- Revisions: v1 he ran straight into the line (rejected: looks deliberate); v2 landed then stumbled into it (rejected: a skilled runner would dodge); v3 a gust throws a sheet over him mid-air and he trips on a waist-high line (approved), plus the get-up and floor-struggle beats from v1.

## UGC promo 2: ad executive "The revolution is here" (approved 3 Dec 2026)
- Final: 24.2 s, 1080×1920, Higgsfield media `cbfd7c07-4a43-4baa-9a9e-ba4383baa1f9`. Scheduled for Thu 3 Dec, 7.30pm (see `content/schedule-2026-12-03.md`).
- One take on MAGI-2 (job `42fe860b-992e-4440-8988-0e2240c5d52b`, 20 s, native audio, 50 credits), 1962 Chicago office, slow dolly-in from waist-up to a close-up. Start frame: gpt_image_2_5 still `33c3fb54`, edited so the contract faces him and the phone and coffee sit on his right (Kunal's notes).
- Prompt pattern that worked: beats written with timestamps (lean in 0–2 s, lines at 2–14 s, signs on "The revolution is here" at 14–17 s, looks up for "Are you ready?" at 17–20 s). The transcript matched the script word for word on the first take.
- Music: elevenlabs_music_v2_5 early-60s cool jazz, low under dialogue and raised on the end card; end card re-rendered at 2× for 1080p.
- Cost: about 55 Higgsfield credits (stills, video, music); about 110 ElevenLabs credits for the speech check.
