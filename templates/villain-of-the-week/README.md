# Villain of the week (motion graphic, GSAP)

Episode 2, "The Shoot Bill" (13 Dec 2026): `shoot-bill.html`. Final video: Higgsfield media 9f1df6f1-2176-4454-864e-2dfd51b18bb9
(https://d2ol7oe51mr4n9.cloudfront.net/user_3JLxLqseTFEEi53NcuCzn01JulO/9f1df6f1-2176-4454-864e-2dfd51b18bb9.mp4).
Episode 1 "The Empty Feed": video 71adb046-c810-4df5-b4bd-07775ae079dc (its build files were lost with an old container).

## Build
1. Copy `assets/fonts/montserrat-latin.woff2` and `inter-latin.woff2` next to the HTML, and `npm i gsap@3.12.5` here.
2. `NODE_PATH=$(npm root -g) PAGE=shoot-bill.html node rend.js frames` (1080×1920, 14 s × 24 fps; `TIMES=1,5,9 node rend.js stills` for checks).
3. Sound: the series reuses episode 1's audio (villain sting, then the engine track):
   `ffmpeg -i <ep1.mp4> -vn -c:a copy a1.m4a`, then
   `ffmpeg -framerate 24 -i frames/%04d.png -i a1.m4a -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -b:a 192k -shortest -movflags +faststart out.mp4`.
   Keep the music change ("Its weakness?") at about 6.7–7.6 s so it lands on the sting-to-engine switch.

## Structure (keep for every episode)
0–2.4 s villain name slams in · 2.5–6.6 s the pain, shown with a real object · 6.75 s "Its weakness?" · 7.6–10.8 s "Your content engine." (rainbow) fixes it · 11.1–14 s end card.

`img/`: AI-made tiles for fictional brands only (our fashion series and website reels). Never use client or real-brand work.
