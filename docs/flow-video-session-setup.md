# Setting up a Claude session that runs Google Flow in your Chrome

A cloud session (like the one that wrote this) can't reach your browser. Flow work needs a session on your own computer, with the Claude in Chrome extension connected. Menu names in the Claude apps change from time to time, so look for the closest match.

## One-time setup (about 15 minutes)
1. **Claude desktop app:** download it from claude.ai/download, install it, and sign in with the same Claude account you use here.
2. **Claude in Chrome extension:**
   - Open the Chrome Web Store and search for "Claude", published by Anthropic.
   - Add it to Chrome, pin it, open it, and sign in with the same Claude account.
3. **Google Flow:** in that same Chrome, open labs.google/fx/tools/flow and sign in with the Google account that has your AI Pro plan.
   - Check the credits: click your profile picture, top right.
4. **The project files on your computer.** The new session needs the scripts and playbook, so it needs a local copy of the 4chouse repo:
   - Easiest: install GitHub Desktop, sign in, then **Clone repository** → `kunalchopra001-commits/4chouse`.
   - Then switch to the branch `ccr-413194e0-2uvjsu`.
   - Or ask the new session to clone it for you.

## Start the video session
1. In the Claude desktop app, open **Claude Code** (the Code tab).
2. Start a **new session** on your computer (local, not cloud) in the `4chouse` folder you cloned.
3. Make sure Chrome is open with the extension signed in.
   - The first time Claude uses the browser, it asks you to allow access.
   - Allow labs.google when the extension asks.
4. Paste the starter prompt below.

## Starter prompt
```
We're producing three UGC-style ads in Google Flow through Claude in Chrome. Read these first:
- content/google-flow-playbook.md (Flow rules, credits, prompt method, 4C House rules)
- content/scripts/ugc-offline-businesses.md (the three scripts, character images, clip prompts, credit plan)
- brand/4C-House-Brand-Book.md (brand rules)

Rules: no likeness of Kunal and no "AI Kunal". Only the fictional AI people in the scripts. Label everything as AI-generated. Ask me before each batch that spends Flow credits, and tell me the credit balance before and after. Keep a log of every generation (prompt, model, credits, take chosen) in content/scripts/ugc-offline-businesses-log.md.

Start with Ad 2 ("Do you have Instagram?"):
1. Open Flow in a new Chrome tab and check the credit balance and current model costs.
2. Make the three character images (tailor, mechanic, grocery owner).
3. Show me the images before any video generation.
```

## Tips
- Keep the Chrome window open and don't use that tab while Claude works in it.
- **If a file dialog opens** (uploading a reference image), choose the file yourself, then tell Claude to carry on.
- **Finished clips** download to your Downloads folder.
  - The video session can then cut them, add captions and the end card.
  - It can also upload them to Higgsfield or Drive straight away.
- Don't trigger browser pop-up dialogs (for example "Delete project?") while Claude is working. They block the extension until you close them by hand.
