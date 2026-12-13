# "Never left this desk": shoot-anywhere reel (script draft 1, nothing produced)

**Status:** script for Kunal's review, 13 Dec 2026. No credits spent.
**Format:** vertical 9:16, 540×960, 24 fps, about 25 s including the end card. Instagram Reels and TikTok.
**Job:** sell. **One message:** we can put your brand anywhere in the UAE without a shoot, and a person checks every frame.

## Where the idea comes from
Virone Media's best-performing reel (55.7k views, 30 Sep 2026) uses this format: a presenter at one desk while the world behind them changes. We're borrowing the format only. The host, lines, locations, running gag and ending below are ours (No-Slop check 9: original).

How ours differs:
- **The founder hosts it** (the labelled AI Kunal), not a generic presenter.
- **UAE only.** No Times Square.
- **The time of day moves the story along**, from sunrise to night.
- **The payoff is a physical gag:** desert sand is still on the keyboard back at the office.

## Host
- **Default: AI Kunal.** Soul character `c653428d-c48a-4c43-96a8-8094152529c5`, first-choice look (navy suit, burgundy tie, job `060fdbf9-7517-4ed9-835d-5127db8efd3c`).
  - Seated at a walnut desk, framed from mid-chest up, camera slightly above eye level, completely clean-shaven, shirt buttoned with tie.
  - Voice: Kunal's ElevenLabs clone (`N14Gx3SqxTqgspwueriQ`).
  - On-screen label "AI version of Kunal", and the platform AI label switched on.
- **Fallback, if Kunal would rather not appear:** a fictional AI presenter. They speak only about what 4C House makes, never as a customer.

## The desk (identical in every location)
Walnut desk, laptop, a white coffee mug, a small cyan 4C tile as a desk object, and a notebook and pen. The objects stay in the same places in every shot. That sameness is the joke: only the world behind the desk changes.

## Script

| Time | Location (small cyan label, lower left) | Picture | Line (Kunal's voice) |
|---|---|---|---|
| 0–3 s | **LIWA DUNES · 6:12 AM** | Sunrise over the dunes. Wind lifts fine sand across the desk and his tie flutters. Slow push in. | Knowing half smile, palms up, speed 7: "This morning, I shot an ad in the desert." |
| 3–6 s | **DUBAI MARINA · 1:05 PM** | Hard cut as the mug lands on the desk. Midday sun, yachts drifting behind him, people on the promenade. Static camera; the background carries the movement. | Lifts the mug and sips, then sets it down: "Lunch at the Marina." |
| 6–9 s | **AL FAHIDI · 4:40 PM** | Wind towers, coral-stone walls, lanterns swaying slightly. Slow drift to the left. | Small amused nod: "Tea in Al Fahidi." |
| 9–13 s | **4C HOUSE · 7:30 PM** | His own office at night, city lights in the window. Static. He glances down, notices sand on the keyboard and brushes it off with two fingers. | Looks back into the lens, dry, speed 5: "And I never left this desk." Then a one-second pause, holding the look. |
| 13–18 s | same | Quick push in to a closer shot on "No slop." | Palms down and steady, speed 3–4, falling pitch: "No crew. No permits. No slop." |
| 18–21 s | same | Hold. | Warm half smile: "Just people who check every frame." |
| 21–25 s | End card | Brand end card per the brand book: network background, 4C tile, neon "4C House", rainbow "AI as a Service.", service pills one by one, "Book your package" in crayon yellow, 4chouse.com button, small "AI-generated" note. | (music only) |

**Word count:** about 32 words, which fits 21 s with the pause.

### Why it should hold attention
- **Hook (the Spark):** the first frame is already the surprise: a man in a suit at a desk in the dunes.
- **Story type:** humour, from the gap between where he appears to be and where he really is. The sand pays it off.
- **The Point:** "The reason I'm telling you this is…" You can get location-quality content without a location shoot, and a human still checks it. The CTA is "Book your package".

## Production plan (after a credit top-up)
| Step | Tool | Notes |
|---|---|---|
| 1. Four stills, same desk and framing in each location | Higgsfield `soul_2` with the Kunal character | About 0.1 credit each. Show Kunal before any video. Light Kunal to match each location (warm sunrise, hard noon, golden afternoon, tungsten night). |
| 2. Voiceover | ElevenLabs, Kunal clone | Record the whole script in one take so the voice is consistent, then cut it into per-shot segments. |
| 3. Talking shots | Higgsfield `seedance_2_0_mini`, 480p | One clip per location from its still, with that segment as `audio_references` and the beat written in the prompt using the template in playbook section 9. The office beats (9–21 s) may need 2–3 clips. |
| 4. Music | `elevenlabs_music_v2_5`, instrumental | Light oud over a soft electronic pulse. Duck it under the voice, loudnorm to -14 LUFS, short fade. No sound effects except one soft whoosh on the cuts at most. |
| 5. Overlays and end card | GSAP in HTML, rendered with Playwright | Location labels (Montserrat caps, cyan), burned-in English captions in crayon yellow, "AI version of Kunal" label, end card. |
| 6. Checks | speech-to-text, `tools/film-gate/film_gate.py`, independent frame review | Sand and desk objects must match between shots. Check the hands on the mug and the sand brush (extra fingers, objects popping). |

**Toolkits:** Higgsfield for the realistic shots plus GSAP for the overlays and end card. lemo-opuscar, Remotion and Three.js aren't needed: this is photoreal footage and a one-off.

**Estimated cost:** about 15–20 Higgsfield credits (4 stills ≈ 0.4, about 6 Seedance Mini clips at 2.5 each, plus one or two retakes). I'll get exact quotes before generating. Balance now: about 0.81.

**Film gate pre-check:** the camera moves vary (push, static, drift, static, quick push, hold). There's a concrete object in every shot (desk, mug, sand). The background is alive in every shot (sand, water, lanterns, city lights). One palette per location, and one look for the host throughout.

## Options for Kunal
1. **Arabic subtitles:** a second version with Arabic subtitles under the English. Virone's Arabic-subtitled reels did well.
2. **A fifth location** (Hatta dam kayaks, or the Abu Dhabi Corniche) if we want the reel nearer 30 s.

## Captions (draft)
**Instagram:**
> Desert at sunrise. Marina at lunch. Al Fahidi by four. Never left the desk.
> No crew, no permits, no slop. Every frame checked by a person before it goes out.
> This is an AI version of me, made by 4C House. Want your brand filmed anywhere in the UAE? Book your package at 4chouse.com
> #DubaiMarketing #AIContent #UAEBusiness #ContentCreation

**TikTok:** "Shot in the desert, the Marina and Al Fahidi. Never left the desk. AI version of me, made by 4C House. 4chouse.com"

**Pinned comment:** "Which UAE spot should I 'visit' next?"
**Cover frame:** the desert shot at 1 s, with the "LIWA DUNES · 6:12 AM" label.
**Posting time:** a weekday evening, about 7.30 pm Dubai time.
**AI label:** on, on both platforms.

## Stills, round 1 (13 Dec 2026, soul_2, 9:16, 2k, 0.12 credits each)
| Location | Job id | Verdict |
|---|---|---|
| Liwa dunes | 37440cba-1dbb-4053-b753-9f3b462d6b36 | Keep. Good light, tie in the wind. Faint Apple logo on the laptop. |
| Dubai Marina | 7ebdf388-f5a6-4592-80c3-093927227156 | Redo. Chin raised (breaks the avatar framing rule), large Apple logo, cappuccino and saucer instead of the white mug. |
| Al Fahidi | 9b1782f9-ef1b-4dae-8f59-9d2cfdfaa4f2 | Redo. Chin raised, and the lane reads as a generic fort (battlements), not Al Fahidi wind towers. Apple logo. |
| 4C House, night | fb5d478c-ec7a-4534-9e1a-126844246f0f | Keep with a note. Good framing and skyline. The sand is a heap and could be lighter; expression is flat, which the video can fix. |

Fixes for the redo prompts: "plain unbranded matte-grey laptop, no logo"; "head level, chin slightly down"; for Al Fahidi, name the square wind towers with vertical slots, palm-frond (barasti) shades and arched wooden doors, and say "no battlements".
