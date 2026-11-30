# "Slop or not?" carousel series: AI slop poster vs the tasteful version

**Based on** `ai-slop-tells.md`. Five slides at 1080×1350:
1. Hook
2. The slop poster, stamped "AI SLOP"
3. The tasteful version, tagged "✓ 4C HOUSE"
4. What we fixed: four ✕ → ✓ rows
5. Call to action

Every business is fictional, and both posters are labelled as AI-made.

## 1. Bakery: "Morning Crumb" (sample, 30 Nov; waiting for Kunal's review)
- **Slop poster** (gpt_image_2_5): 01c8ac17. It shows:
  - a teal-orange glare
  - gold chrome type and a font salad
  - a "50% OFF" starburst and a ribbon banner
  - frozen chocolate splashes and plastic croissants
- **Slop alternate:** e5ce0f04, which has a waxy-skinned "baker". Keep it for the beauty episode or a later one.
- **Tasteful photo:** 42e698ee, a baker's hand on a croissant tray in window light. Alternate: 4738fbf1, overhead sourdough.
- **Type:** Fraunces, set in HTML. The slides use Montserrat and Inter.
- **Files:** scratchpad/slop/bakery/bakery-slide-1..5.jpg (build: mk.py, shot.js)
- **Caption:** see the chat of 30 Nov.

### Bakery v2 (30 Nov, after Kunal's feedback)
- **Kunal's note on v1:** the tray was messy, with too many crumbs, and the croissants weren't aligned the way a baker lays a tray.
- **New hero:** 1a414e58, croissants in neat rows at the same angle on clean parchment. Alternate: e7ec3129, an overhead grid.
- **More good examples added:** torn croissant with coffee 9c88d881, display counter eb615c2b, sourdough scoring b06409fd.
- **Now 8 slides:**
  1. hook
  2. slop
  3. tray hero
  4. pull apart
  5. counter
  6. shaped by hand
  7. what we fixed
  8. call to action
- **Render note:** embed images as resized JPEGs and wait for them to decode before the screenshot. Large PNG data URIs rendered half-grey.

### Bakery: posted 30 Nov
- **Instagram carousel (8 slides):** https://www.instagram.com/p/DgWuqAJkbTP/ (10.10am Dubai)
- **LinkedIn multi-image post on Kunal's profile:** https://www.linkedin.com/feed/update/urn:li:ugcPost:7533050193236156416/
- **TikTok video version:** 22 s at 1080×1920. Slides with a slow zoom and a hard cut from slop to good. Music c31d813b: a cheesy fanfare over the slop slide, then lo-fi jazz. Video media 3d2203fd. Kunal posts it from the TikTok form (session 2aef5ae7). Build: scratchpad/slop/bakery/tt/make.py
- The slide uploads (Higgsfield media) are a37230a0, 3ff77a4f, f7b31df2, d66969c3, 1868de82, 2436b792, 272580df and f1e1815e.

## 2. Juice bar: "Squeeze Street" (30 Nov, waiting for Kunal)
- **Slop:** 5531babf
- **Good images:**
  - hand press e8598398
  - green juice 5c3cfd51
  - fridge bottles b21809d9 (labels checked: Orange, Green, Beet, Watermelon)
  - pineapple prep 2d4afa80
- **Headlines:**
  - "Pressed *while you wait.*"
  - "Green, *the honest way.*"
  - "Cold-pressed *this morning.*"
  - "Cut by hand, *every morning.*"

## 3. Shawarma: "Fahm" (fahm means charcoal in Arabic; 30 Nov, waiting for Kunal)
- **Slop:** 346c7444
- **Good images:**
  - spit carving e7e2ae16
  - wrap cut open f900845b
  - Arabic plate 68beb992
  - rolling wraps f98366bf
- **Headlines:**
  - "Off the spit, *onto the bread.*"
  - "Cut it open. *See the toum.*"
  - "The plate, *done properly.*"
  - "Rolled tight, *one wrap at a time.*"
- **Build:** scratchpad/slop/build.py + cfg.json + shotall.js. This is the reusable template for every business.

## 4. Nail studio: "Lacquer Room" (30 Nov, waiting for Kunal)
- **Slop:** ab6384d9
- **Good images:**
  - painting 48f6a82f
  - burgundy nails with coffee 304b5f1e
  - polish wall 3c2ae22c
  - cuticle prep 2fd2b19b

## 5. Abaya boutique: "Sadu Atelier" (30 Nov, waiting for Kunal)
- **Slop:** aa6da362
- **Good images:**
  - courtyard walk 3278a16c
  - embroidered cuff 297c2194
  - tonal rail 0d4e526b
  - hand embroidery 0bd5ef01
- No religious symbols in either version.

## 6. Skincare: "Noor & Clay" (30 Nov, waiting for Kunal)
- **Slop:** e872c196. Its tells include fake proof claims: "CLINICALLY PROVEN" and "DERMATOLOGIST'S CHOICE".
- **Good images:**
  - face oil bottle cb9eacd5
  - real skin 804903c2
  - range shelf 5d19f6aa (labels checked: Cleanser, Toner, Face Oil, Clay Mask)
  - clay mixing 23a6e061

## Still to make
- Posting plan and captions for all six.

### Bakery v3 (30 Nov, Kunal's notes)
- **Hook (final):** "AI slop is man-made." then, in bold yellow, "Good design is made by humans." Subline: "Same bakery. Same AI. Human approved." Approved by Kunal on 30 Nov.
- **Slide 3 subline:** "Butter croissants, fresh from the oven every morning." This drops the odd "baked in rows" claim.
- **Slide 5:** new counter e4a1076d. Four matching oak boards, with kraft name cards reading Croissant, Pain au Chocolat, Cardamom Bun and Berry Tart (spelling checked).
- **Slide 6:** "Shaped by hand, one loaf at a time." / "Sourdough, proofed overnight."
- **Slide 7:** "AI isn't the problem. The humans approving it are."
- **Rule for the series:** AI-written text in a photo is allowed only after we've checked every word. Prices are never AI-written.
