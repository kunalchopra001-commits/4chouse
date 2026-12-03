# Marketing Math in 30 Seconds: series plan

**Started:** 3 Dec 2026.

**Built from:**
- `content/performance-marketing-playbook.md`, for the facts;
- `content/storytelling-playbook.md` section 9, for the Vinh Giang performance direction.

## Format: one recipe for every episode

| Time | What's on screen | How it's made | Cost |
|---|---|---|---|
| 0–3 s | **Hook**: host to camera, starting on the "Spark" (the peak moment) | Host clip | See "Host options" |
| 3–20 s | **The math**: kinetic type, numbers counting up, one formula built on screen | Code (GSAP/Three.js), like the kinetic-type demo | 0 credits |
| 20–26 s | **The Point**: host to camera, "here's why it matters" | Host clip | See "Host options" |
| 26–30 s | **End card**: "Follow for part N+1" and 4chouse.com | Existing end card | 0 |

**Format rules:**
- **Length:** 25–30 s, about 65–75 spoken words.
- **Content:** one number or idea per episode, with worked examples in AED. No invented statistics: examples say "say…" and use round numbers.
- **Look:** 4C brand colours for the math segment. The series title card stays the same every week, so viewers recognise it.
- **Captions:** on screen all the way through, since about 85% of people watch with the sound off.
- **Labels:** "AI-generated host" when an AI person appears; "AI voice" when only the voice is AI.

## Host options

1. **Kunal on camera (recommended).**
   - Film the hook and the point, about 10 s per episode, on a phone.
   - 0 credits, and the most trust: the face of the agency.
   - Can batch-film 6 episodes in one 30-minute sitting.
2. **AI host via Cameo face-swap.**
   - Kunal films the performance and Higgsfield Cameo swaps in a fictional AI host.
   - Real human body language survives the swap, which beats any generated avatar.
   - We have **2 free Cameo generations** left. After that it costs credits.
3. **Fully generated avatar** (Wan 2.7 talking video).
   - About **12 credits per 8 s**, so about 24 credits per episode.
   - That's more than our balance (about 21.7), so not possible this week.
4. **Faceless.** Kinetic type plus an AI voiceover only. Cheapest after option 1 (about 100–200 ElevenLabs credits), but weaker for trust.

## Episode list (first 10)

| # | Title / hook | The math | Playbook link |
|---|---|---|---|
| 1 | "How much should a lead cost you?" | Max CPA = sale × margin; Max CPL = Max CPA × close rate | §1 |
| 2 | "Your ads didn't stop working. They got tired." | Frequency over 3, CTR falling, CPM rising → refresh every 2–4 weeks | §2 |
| 3 | "Meta wants 20 ads, not 1." | Andromeda groups look-alike ads; 10–20 distinct concepts | §2 |
| 4 | "CPM, CPC, CTR: the only 3 you need" | 1,000 views, 1% click → cost per click | §1 |
| 5 | "Why cheap leads are expensive" | A AED 20 lead closing 2% vs a AED 80 lead closing 20% = AED 1,000 vs AED 400 per customer | §2 lead quality |
| 6 | "Spend 10% on being wrong" | 5–10% test budget, a hypothesis and an end date | §7 |
| 7 | "Your landing page is writing your Google ads" | AI Max writes copy from your H1 | §3 |
| 8 | "One link, three names" | UTM naming, so you know which post paid off | §5 |
| 9 | "ROAS lies (sometimes)" | ROAS vs margin: 3× ROAS at 25% margin loses money | §1 |
| 10 | "The 60/30/10 split" | Prospecting / retargeting / closing | §7 |

## Episode 1 script: "How much should a lead cost you?"

**Story type:** stakes (the viewer is losing money without knowing it).

**The Point:** "The reason I'm telling you this…": you can't judge an ad until you know this number.

```
0–3s:   knowing half smile → palms down, steady → says, speed 7 / vol 5: "Most businesses run ads without knowing one number."
3–5s:   eyebrows up → hand to chin → says, speed 5: "How much can you afford to pay for a lead?"
5–18s:  [KINETIC MATH, voiceover over type]
        "Say your average sale is two thousand dirhams." → AED 2,000 counts up
        "You keep forty percent." → × 40% = AED 800 (label: what you can spend to win a customer)
        "One in four leads buys." → × 1/4
        [1 s pause, on screen: = ?]
        "So your max cost per lead is…" → AED 200 slams in, punch zoom
18–22s: certain, slight nod → palms down → says, speed 3 / vol 5: "Two hundred. Pay more, you're losing money."
22–25s: warm smile → palms up → says, speed 6: "Pay less? Now you know when to scale."
25–30s: END CARD: "Follow for Marketing Math #2: why your ads get tired" · 4chouse.com
```

**Words:** 68.

**On-screen formula (stays up from 14 s):** `Max CPL = Sale × Margin × Close rate`

## Episode 2 script: "Your ads didn't stop working. They got tired."

**Story type:** stakes / reveal.

**The Point:** fatigue is predictable, so plan new creative before it hits.

```
0–3s:   mock-sad face → gestures to an imaginary phone at chest height → says, speed 7: "Your ad didn't stop working."
3–4s:   [1 s pause] small smile → says, speed 4: "It got tired."
4–18s:  [KINETIC MATH]
        "Same people see it again and again." → frequency meter climbs 1… 2… 3+ (turns red)
        "Clicks drop." → CTR line falls
        "Costs climb." → CPM line rises
        "That's ad fatigue." → stamp: AD FATIGUE
18–23s: confident → palms down → says, speed 4: "The fix isn't more budget. It's new creative, every two to four weeks."
23–26s: palms up → says, speed 6: "That's literally what we make."
26–30s: END CARD: "Follow for #3: why Meta wants 20 ads, not 1" · 4chouse.com
```

## Episode 3 script: "Meta wants 20 ads, not 1."

**Story type:** surprise. A rule changed and most people missed it.

**The Point:** variety beats tweaks. This sets up the Creative Refresh package.

```
0–3s:   raised eyebrows → holds up one finger at chest height → says, speed 7: "If you're running one ad on Meta… you're invisible."
3–6s:   hand to chin → says, speed 5: "Here's what changed."
6–19s:  [KINETIC: a grid of 20 cards; look-alike cards collapse into one stack]
        "Meta's system groups ads that look alike." → 5 similar cards merge into 1
        "Change the background? Same ad." → card flips, stays in the same stack
        "Different hook, different person, different format?" → cards fan out into distinct stacks
        "Now you're in the race." → 10–20 stacks light up
19–24s: certain → palms down → says, speed 3: "Ten to twenty genuinely different ads. Refreshed every few weeks."
24–27s: half smile → palms up → says: "Too many to make by hand? That's our job."
27–30s: END CARD: "Book your package · 4chouse.com"
```

## Production checklist for each episode

1. Lock the script with Kunal, keeping to the beat template.
2. **Host:**
   - Kunal films hook and point: vertical, waist-up, window light, gestures at chest height.
   - Or a Cameo swap, or a VO only.
3. **Math segment:** code render (kinetic type) at 540×960, 24 fps, timed to the voiceover's word timings.
4. **Mix:**
   - music ducked under the voice, loudness −14 LUFS;
   - captions burned in;
   - AI label where needed.
5. **Film gate and frame check**, then post on IG, LinkedIn and TikTok the same day each week.

## Posting rhythm

- **Two episodes a week**, e.g. Tue and Fri at 7.30 pm Dubai.
- Batch-produce 4 episodes at a time, so posting never waits on production.
