# UGC-style ads: businesses with no online presence (scripts, 13 Dec 2026)

Kunal: "do the scripts now. also not to use my likeliness or ai kunal in any of these. but we can have different ai generated people."

**Audience:** Dubai owners of small shops (cafés, tailors, garages, groceries, salons) that have no Google listing, no Instagram, or an abandoned one.
**Goal:** they recognise themselves, smile, and book a free call.
**Tool:** Google Flow (Google AI Pro, 1,000 credits). Method and rules: `content/google-flow-playbook.md`.

## Rules for all three
- Every person is AI-generated and fictional. None are customers or testimonials, and none is Kunal.
- On-screen label for the whole video, top corner: **"AI-generated story"**.
- End card: **"AI-generated · Made by 4C House"**.
- No business names, no readable shop signs and no logos in the frames. Arabic text in generated frames has come out broken before, so prompts ask for signs that are out of focus or unreadable.
- 9:16 vertical. Each spoken line fits in one 8-second clip.
- Every clip prompt ends with **"(no subtitles)"**. Captions are added in the edit (white, bold, centred, lower third, burned in).
- **Two takes per talking clip.** Keep the better face and lip-sync, then check hands, teeth, eyes and any text.
- **The promise stays true:** posts every week, Instagram, and Google Business Profile set up and kept fresh (all listed on 4chouse.com).
- **Shared end card for all three (4 s):** built in code from the villain-of-the-week end card (`templates/villain-of-the-week/`): 4C tile, "4C House / OF ADVERTISING", the line for that ad, a yellow "Book your free call" button, "4CHOUSE.COM" and the label.

## Credit plan (1,000 available)

| Ad | Model | Clips × takes | Credits |
|---|---|---|---|
| 1 "Google says we're closed" | Omni Flash 720p, 8 s (24 cr), with a voice reference so the owner sounds the same in every clip; one silent cutaway on Veo 3.1 Lite (10 cr) | 3 × 2 talking + 1 × 2 cutaway | ~165 |
| 2 "Do you have Instagram?" | Veo 3.1 Lite, 8 s (10 cr). Each person speaks once, so no voice match is needed | 4 × 2 | ~80 |
| 3 "Search your shop" | Omni Flash 720p, 8 s (24 cr), with a voice reference | 4 × 2 | ~190 |
| Retakes buffer | | | ~150 |
| **Total** | | | **~585** |

- Character images are free in Flow.
- The free 50 daily credits cover small fixes.
- Check the live costs in Flow (Settings) before starting. If Omni Flash costs more than shown, use Lite and accept small voice changes between clips.

---

## Ad 1: "Google says we're closed" (about 34 s)

**Hook:** a proud owner finds out the internet thinks he shut down.
**Character, café owner:** a man in his late 50s, South Asian, neatly trimmed grey beard, rimless glasses, white short-sleeve shirt, brown apron. Warm and proud, a little stubborn.
**Setting:** a small, busy, old-Dubai karak café. A steel counter, a big dented pot of karak tea steaming on a gas ring, glass cups, morning light from the street.

**Character image (Flow image, Nano Banana, 9:16):**
```
Photorealistic portrait, vertical 9:16. A man in his late 50s, South Asian, neatly trimmed grey beard, rimless glasses, white short-sleeve cotton shirt, brown apron, standing behind a steel counter in a small old-Dubai karak tea café, a dented steel pot steaming on a gas ring beside him, glass tea cups on a tray. Soft morning daylight from the street, natural skin texture, shot on a phone, slightly grainy. Facing the camera, friendly, head level. No readable text or signs anywhere.
```
Also make a three-quarter view with the same prompt plus "turned three-quarters to the left". Save both to a collection named "Ad1 café owner".

**Voice reference (Omni Flash):** "warm, slightly husky, mid-pace, South Asian-accented English." Save the first good take's voice and reuse it.

| # | Time | Picture | Line (spoken) | On-screen caption |
|---|---|---|---|---|
| 1 | 0–8 s | Selfie, phone at arm's length, behind the counter, pot steaming | "Fifteen years I make karak on this street. Today a customer tells me Google says we're closed." | GOOGLE SAYS WE'RE CLOSED? |
| 2 | 8–16 s | Selfie, he turns the phone to the busy café across the road (blurred, people queuing), then back to his face | "Closed? I never closed one day. Not even Eid. And now they queue over there." | |
| 3 | 16–22 s | Cutaway, no speech: his hand pours karak from height into a glass, steam, an empty stool | (SFX only) | |
| 4 | 22–30 s | Selfie, he laughs, shakes his head, then nods, determined | "My son says, 'Abba, if you are not online, you don't exist.' Okay. Let's exist." | LET'S EXIST. |
| End | 4 s | End card | | Open for years. Invisible online? We put you on Google and Instagram, with posts every week. |

**Clip prompts (Ingredients: the two "Ad1 café owner" images):**

Clip 1:
```
A selfie video of the café owner in the brown apron, holding the phone at arm's length, his arm visible in frame, standing behind the steel counter of his small karak tea café, a dented steel pot steaming on a gas ring behind him. Morning daylight from the street, shot on a phone, slightly grainy, natural handheld shake. He looks into the camera, puzzled and a little offended, and says: "Fifteen years I make karak on this street. Today a customer tells me Google says we're closed." Ambient noise: street traffic, a gas ring hissing, cups clinking. No music. Out-of-focus background, no readable signs. (no subtitles)
```
Clip 2:
```
A selfie video of the café owner in the brown apron, holding the phone at arm's length. He turns the phone to show a busy modern café across the narrow street, out of focus, with a queue of people outside, then turns it back to his own face, eyebrows raised. He says: "Closed? I never closed one day. Not even Eid. And now they queue over there." Shot on a phone, slightly grainy, natural handheld movement, daylight. Ambient noise: street chatter, a car passing. No music, no readable signs. (no subtitles)
```
Clip 3 (Veo 3.1 Lite, 6 s, no Ingredients needed):
```
Close-up, handheld phone footage: a man's hand in a white shirt pours steaming karak tea from a dented steel pot held high into a small glass on a steel counter, a long stream of tea, steam rising in morning light, an empty wooden stool at the edge of frame. Slightly grainy, shot on a phone. SFX: tea pouring, glass on steel. Ambient noise: quiet street. No music, no speech, no text. (no subtitles)
```
Clip 4:
```
A selfie video of the café owner in the brown apron, holding the phone at arm's length behind his counter. He laughs and shakes his head, then nods, decided, and says: "My son says, 'Abba, if you are not online, you don't exist.' Okay. Let's exist." Warm morning light, shot on a phone, slightly grainy, natural handheld shake. Ambient noise: the café, a kettle. No music, no readable signs. (no subtitles)
```

**End card line:** "Open for years. Invisible online?" / "We put you on Google and Instagram, with posts every week."

**Caption:**
> Fifteen years open. Online? "Permanently closed." ☕
> If customers can't find you on Google or Instagram, they find the café across the road. We set up your Google Business Profile and Instagram, and post for you every week.
> AI-generated story; the café owner is fictional. Free call: 4chouse.com
> #DubaiBusiness #SmallBusinessUAE #DubaiCafe #GoogleBusinessProfile #4CHouse

---

## Ad 2: "Do you have Instagram?" (about 28 s)

**Format:** street-interview skit. We hear an off-camera interviewer and see her hand holding a small microphone with a plain black windscreen (no logo). Three fictional owners each answer once. Their honesty is the joke.
**Interviewer voice:** friendly young woman, neutral English, upbeat. She is never seen.

**Character images (one each, Flow image, 9:16, "photorealistic, shot on a phone, daylight, no readable text"):**
- **Tailor:** man in his 60s, South Asian, measuring tape round his neck, tailor's chalk on his shirt pocket, sitting at an old sewing machine in a narrow shop full of fabric rolls.
- **Mechanic:** man in his 40s, Arab, grey overalls, wiping his hands on a rag, an open car bonnet behind him in a small garage.
- **Grocery owner:** woman in her 40s, Filipino, green shop apron, behind a small grocery counter with snacks, phone top-up cards and an egg tray.

| # | Time | Picture | Lines | Caption |
|---|---|---|---|---|
| 1 | 0–2 s | Mic pushed into frame towards the tailor | Interviewer: "Does your shop have Instagram?" | DOES YOUR SHOP HAVE INSTAGRAM? |
| 1 | 2–8 s | Tailor looks up from the machine, unimpressed | "Instagram? My customers know where I am. Same chair, thirty years." | |
| 2 | 8–16 s | Mechanic in the garage | Interviewer: "And yours?" Mechanic: "My nephew made one. He has the password. He lives in Canada." | |
| 3 | 16–24 s | Grocery owner, proud | Interviewer: "Instagram?" Grocery owner: "Yes! One post. Twenty nineteen. A photo of the eggs." | |
| End | 4 s | End card | | Your nephew is busy. We'll post for you, every week. |

**Clip prompts (Veo 3.1 Lite, Ingredients: that person's image):**

Clip 1:
```
Handheld street-interview video, vertical, shot on a phone. A woman's hand holds a small black microphone with a plain windscreen into frame towards the tailor with the measuring tape round his neck, sitting at an old sewing machine in his narrow shop full of fabric rolls. An off-camera young woman asks in a friendly upbeat voice: "Does your shop have Instagram?" He looks up, unimpressed, and says: "Instagram? My customers know where I am. Same chair, thirty years." Daylight, slightly grainy. Ambient noise: a sewing machine stopping, street sounds. No music, no readable text or signs. (no subtitles)
```
Clip 2:
```
Handheld street-interview video, vertical, shot on a phone. A woman's hand holds a small black microphone with a plain windscreen towards the mechanic in grey overalls, wiping his hands on a rag, an open car bonnet behind him in a small garage. An off-camera young woman asks: "And yours?" He shrugs and says: "My nephew made one. He has the password. He lives in Canada." Daylight, slightly grainy. Ambient noise: a garage, a distant drill. No music, no readable text or signs. (no subtitles)
```
Clip 3:
```
Handheld street-interview video, vertical, shot on a phone. A woman's hand holds a small black microphone with a plain windscreen towards the grocery owner in the green apron behind a small counter with snacks and a tray of eggs. An off-camera young woman asks: "Instagram?" The grocery owner brightens, proud, and says: "Yes! One post. Twenty nineteen. A photo of the eggs." She points at the egg tray. Daylight, slightly grainy. Ambient noise: a shop fridge humming, a door chime. No music, no readable text or signs. (no subtitles)
```

**End card line:** "Your nephew is busy." / "We'll post for you, every week."

**Caption:**
> "My nephew has the password." 😅
> Most small shops in Dubai have no Instagram, or one post from 2019. We make the content and post it for you every week, and set up your Google Business Profile.
> AI-generated skit; everyone in it is fictional. Free call: 4chouse.com
> #DubaiBusiness #SmallBusinessUAE #InstagramForBusiness #DubaiShops #4CHouse

---

## Ad 3: "Search your shop" (about 36 s)

**Format:** a selfie walk-and-talk by a fictional AI presenter speaking for 4C House. She is labelled on screen as **"AI presenter"**, as well as "AI-generated". She is not a customer and not staff.
**Presenter:** woman in her early 30s, Emirati, black abaya over a cream top, light shayla, small gold earrings, warm and direct, a bit cheeky.
**Setting:** walking through an old-Dubai souk lane with small shops, late afternoon.

**Character image (Flow image, 9:16):**
```
Photorealistic portrait, vertical 9:16. A woman in her early 30s, Emirati, wearing a black abaya over a cream top and a light shayla, small gold earrings, warm confident smile, standing in a shaded old-Dubai souk lane with small shops, late-afternoon light. Shot on a phone, slightly grainy, natural skin texture, head level. No readable text, signs or logos anywhere.
```
Also a three-quarter view. Collection: "Ad3 presenter".
**Voice reference:** "warm, clear, Emirati-accented English, conversational, quick."

| # | Time | Picture | Line | Caption |
|---|---|---|---|---|
| 1 | 0–8 s | Selfie, walking, phone at arm's length | "Quick test for shop owners. Search your shop's name on Google, right now. Go on, I'll wait." | SEARCH YOUR SHOP. NOW. |
| 2 | 8–16 s | Stops beside a small shop (out of focus), points at it with her free hand | "If nothing comes up, or it says closed, new customers just walked straight past you." | |
| 3 | 16–24 s | Keeps walking, a car passes at the end of the lane | "People don't read shop signs anymore. They check their phone. Usually from the car." | |
| 4 | 24–32 s | Stops, close and friendly | "We set up your Google profile and Instagram, and post for you every week. Link's below." | |
| End | 4 s | End card | | Get found. Book a free call. |

**Clip prompts (Omni Flash, Ingredients: the "Ad3 presenter" images, voice reference after clip 1):**

Clip 1:
```
A selfie video of the presenter in the black abaya and light shayla, holding the phone at arm's length, her arm visible in frame, walking slowly through a shaded old-Dubai souk lane with small shops, late-afternoon light. She looks into the camera, playful, and says: "Quick test for shop owners. Search your shop's name on Google, right now. Go on, I'll wait." Shot on a phone, slightly grainy, natural walking shake. Ambient noise: footsteps, distant chatter. No music. Shop signs out of focus and unreadable. (no subtitles)
```
Clip 2:
```
A selfie video of the presenter in the black abaya, holding the phone at arm's length. She stops beside a small shop, out of focus behind her, points at it with her free hand, and says: "If nothing comes up, or it says closed, new customers just walked straight past you." Late-afternoon light, shot on a phone, slightly grainy, handheld. Ambient noise: souk lane, a shutter rattling. No music, no readable signs. (no subtitles)
```
Clip 3:
```
A selfie video of the presenter in the black abaya walking through the souk lane, phone at arm's length. A car passes slowly at the end of the lane behind her. She says: "People don't read shop signs anymore. They check their phone. Usually from the car." Late-afternoon light, shot on a phone, slightly grainy, natural walking shake. SFX: car passing. No music, no readable signs. (no subtitles)
```
Clip 4:
```
A selfie video of the presenter in the black abaya, stopped in the souk lane, holding the phone a little closer, friendly and direct. She says: "We set up your Google profile and Instagram, and post for you every week. Link's below." Late-afternoon light, shot on a phone, slightly grainy. Ambient noise: soft lane noise. No music, no readable signs. (no subtitles)
```

**End card line:** "Get found." / "Book a free call."

**Caption:**
> Search your shop's name on Google. What comes up? 📍
> If the answer is "nothing" or "closed", customers are walking past you. We set up your Google Business Profile and Instagram, and post for you every week.
> AI presenter, AI-generated video. Free call: 4chouse.com
> #DubaiBusiness #SmallBusinessUAE #GoogleBusinessProfile #DubaiSouk #4CHouse

---

## Production order
1. Ad 2 first: cheapest (~80 credits), and it tests Lite's dialogue and faces.
2. Ad 1.
3. Ad 3.

Then for each ad:
1. Get Kunal's OK on the picks.
2. Cut the clips together, add captions, the label and the end card.
3. Upload to Higgsfield or Drive straight away.
4. Post or run as ads only after Kunal approves.
