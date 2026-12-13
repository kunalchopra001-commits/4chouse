# Google Flow playbook (researched 13 Dec 2026)

**Purpose:** how 4C House uses Google Flow (labs.google/fx/tools/flow) for short videos, especially UGC-style ads.

Flow changes often. Check the model picker and Settings → credit costs before each project.

## 1. What Flow is now
- **Video models**
  - **Veo 3.1 Lite:**
    - 4, 6 or 8 s at 720p, with sound and dialogue.
    - Costs 10 credits per clip (5 on Ultra).
    - Works with Ingredients, Frames and Extend.
  - **Gemini Omni Flash 1.2:**
    - Up to 10 s for everyone; up to 15 s on paid plans.
    - 360p costs 1 credit per second; 720p costs 3 credits per second.
    - Takes Ingredients at any length.
    - Accepts a **voice reference**, which keeps one character's voice the same across clips.
  - **Veo 3.1 Fast and Quality** were reported as leaving Flow on 5 Dec 2026 (third-party source; check the picker).
- **Images:** Nano Banana is built in, and image generation is free in Flow. Use it to make character sheets, start frames and product shots.
- **Editing:**
  - Extend a clip (only 8-second Veo 3.1 clips; extensions are made with Lite).
  - Add or remove objects.
  - Edit images with the lasso tool and natural language.
  - Scenebuilder arranges, trims and previews clips as a sequence.
  - Upscale to 720p or 1080p is free on paid plans for clips up to 10 s.
- **Watermark:** every video carries an invisible SynthID watermark.

## 2. Credits

| Plan | Flow credits | Roughly |
|---|---|---|
| No plan | 50 a day, not carried over | 5 Lite clips a day. Video may be unavailable 2–5pm UTC (6–9pm Dubai) |
| Google AI Plus | +200 a month | +20 Lite clips |
| Google AI Pro ($19.99) | +1,000 a month | +100 Lite clips |
| Google AI Ultra ($99.99 / $199.99) | +10,000 / +25,000 a month | Lite at 5 credits |

- The daily 50 refresh 24 hours after the first generation of the day.
- Monthly credits don't roll over.
- To check your balance: profile picture, top right of Flow.

## 3. Prompt formula (from Google's Veo 3.1 guide)
**Cinematography + Subject + Action + Context + Style and ambience**, then the sound.
- **Camera:** say the shot and the move ("handheld selfie, arm's length", "static medium shot", "slow push-in").
- **Dialogue:** in quotation marks after "says:".
  - Keep each line short enough to say comfortably in about 6 seconds (around 15–20 words).
  - Google notes speech is less likely to be generated if the line doesn't fit the 8-second clip, or if minors are involved.
- **Accent and tone:** name them ("speaks in a warm Emirati-accented English", "calm, slightly tired").
- **Sound:** write "SFX:" for effects and "Ambient noise:" for the background, for example "street traffic, a kettle, no music".
- **Captions:** add **"(no subtitles)"**. Otherwise Veo sometimes burns in misspelled captions. Add captions in the edit.
- **Negatives:** describe what should be there rather than "no X" ("an empty street with no cars" works better than "no vehicles").
- **Gemini:** can expand a rough idea into a full prompt. Always check the result against these rules.

## 4. UGC-style specifics
- **Opening words:** start with **"A selfie video of…"** and mention the arm holding the phone ("holds the phone at arm's length, arm visible in frame"). These phrases reliably produce believable selfie footage.
- **Format:** 9:16 vertical. Use slightly imperfect framing, natural window light, a real room and an ordinary phone look ("slightly grainy, shot on a phone"). Avoid "cinematic" and "4K"; they make it look like an ad.
- **One beat per clip:** one action and one line per clip. Build 15–30 s ads from 3–4 clips cut together, not one long generation.
- **Hook:** it must land in the first 2 seconds. Write the hook line first, then the rest.
- **Two takes:** generate 2 outputs for any shot with a face, then keep the better likeness.

## 5. Keeping a character consistent
1. Make the character once as a clean image in Flow (front-facing, even light, plain background, full outfit; add a three-quarter view). Save it to a collection.
2. Use **Ingredients to Video**, with at most 1 character, 1 object and 1 style reference.
   - Refer to the character by one fixed phrase in every prompt ("the café owner in the green apron").
   - Don't re-describe what the image already shows.
3. Use **Frames to Video** when the first frame must be exact (product position, a specific shop counter). Describe only the motion.
4. **Extend:** describe only the next action. After 3–4 extensions, cut to a new shot.
5. **Voice:** on Omni Flash, add a voice reference so the character sounds the same in every clip.
6. Keep the lighting the same across the whole sequence. Review in Scenebuilder after every 2–3 clips.

## 6. 4C House rules that apply
- AI people are **never presented as real customers or real testimonials**. UGC-style here means:
  - labelled skits with fictional characters and fictional businesses, or
  - the labelled "AI version of Kunal" host (clean-shaven, no low angles, shirt and tie or a hoodie).
- **Labels:**
  - "AI-generated" on screen in every ad.
  - "AI-generated · Made by 4C House" on the end card.
- **Platforms:**
  - **TikTok:** turn on the AI-generated content setting (is_aigc / AI Disclosure tag). Ads without it can be rejected since TikTok's July 2026 policy update.
  - **Meta:** adds "AI info" labels itself.
  - **YouTube:** answer "Yes" to altered or synthetic content.
- No real brands, logos or other companies' branding.
- **Arabic text:** check every Arabic word on screen by eye. Earlier runs produced broken letters.

## 7. Working in Flow through Claude in Chrome
- **Claude can do:**
  - open Flow in a new tab;
  - type prompts and set model, aspect ratio and output count;
  - start generations, wait, compare takes, extend, and arrange clips in Scenebuilder;
  - read the credit balance.
- **Kunal does:**
  - Flow sign-in (already done in his Chrome);
  - allow the site for the extension;
  - pick files in the computer's file dialogs when uploading references;
  - spend approval for each batch.
- **Limits:**
  - It is slower than an API: every step is a screenshot and a click, and a change in Flow's layout can break a step.
  - Downloads land on Kunal's computer, so final clips go to Drive or Higgsfield for editing and posting.
- **Needs:** a session where Claude in Chrome is connected. That's the Claude desktop app, or Claude Code on the computer with the extension. A cloud session can't reach the browser.

## Sources
- Google Cloud, "Ultimate prompting guide for Veo 3.1": cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1
- Google Flow Help, "Manage your Google Flow credits": support.google.com/flow/answer/16526234
- Google blog, "New ways to create and refine content in Flow" (25 Feb 2026); "5 tips for getting started with Flow" (25 Jun 2025)
- Dreamdrive, "Flow Ingredients and Scenebuilder: Consistent Characters" (Oct 2026)
- Replicate, "How to prompt Veo 3 for the best results" (selfie phrasing, "no subtitles")
- CostGoat, Veo pricing (Dec 2026): Fast and Quality retirement in Flow (third-party, unverified)
- Photoroom, "AI Video Ad Disclosure Rules: Meta, TikTok & YouTube" (Nov 2026)
