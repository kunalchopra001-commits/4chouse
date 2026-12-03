# 4C House performance marketing playbook

Researched 3 Dec 2026. The topic list comes from a paid "full stack marketing" course bundle (12 courses, $239). We read only its public sales page, then researched each topic from public sources. No paid course material was used. The sources are listed at the end. Most are agency blogs, so treat every number here as a rule of thumb to test, not a platform rule.

**How to use this:**
- Each topic below has three parts: what it is, best practice now, and how 4C House uses it.
- The "how we use it" lines are the point: to run better ads for ourselves, to sell a sharper package, and to turn what we learn into content.

---

## 1. Foundations (digital marketing basics)

**What it is:** These are the basics of digital marketing:
- funnel stages: awareness → consideration → conversion → retention;
- the offer;
- channels: paid, owned and earned;
- the core metrics: CPM, CTR, CPC, CVR, CPL, CPA, ROAS and LTV.

**Best practice now:**
- Start from the offer and the customer, not the channel. A weak offer can't be saved by targeting.
- Know your unit economics before you spend:
  - Max CPA = average order value × margin.
  - For lead gen, max CPL = max CPA × lead-to-sale rate.
- Match the message to the funnel stage:
  - cold audiences get the hook and the problem;
  - warm audiences get proof and the offer;
  - hot audiences get urgency and the call to action.

**How 4C House uses it:**
- Every client brief starts with offer, audience, max CPL and the one action we want. Add these four fields to the client onboarding form.
- **Content:** a "Marketing math in 30 seconds" kinetic-type reel series, one metric per reel. It's cheap to make with the code-only motion workflow.

## 2. Meta Ads (Facebook and Instagram)

**What it is:** Campaign structure, audiences, Advantage+, creative, lead ads and the pixel/CAPI.

**Best practice now:**
- **Creative is the targeting.**
  - Meta's Andromeda ad-retrieval system groups look-alike ads together, so small variations (a new background, a recoloured button) add almost nothing.
  - What works is conceptually different creatives: different hooks, formats, people and angles.
  - Agencies suggest about 10–20 distinct creatives per campaign.
- **Consolidate.** Run fewer, broader campaigns, mostly Advantage+ with broad audiences. Let the algorithm find buyers.
- **Refresh creative every 2–4 weeks.** These are the fatigue signals:
  - CPM rising while reach stays flat;
  - CTR falling;
  - frequency above about 3.
- **Keep a test budget** of about 20–30% for new creative (Meta's older guidance), or 5–10% for small accounts.
- **Test Advantage+ creative enhancements** (auto-crops, music, text variations) against a control before switching them on account-wide. They can lower CTR.
- **Lead ads for service businesses:**
  - use the "higher intent" form type with a review screen;
  - ask one qualifying question;
  - connect the form to a CRM;
  - send lead stages (qualified, booked, won) back through the Conversions API so Meta optimises for quality leads.
  - Meta reports a 21% lower cost per quality lead with this setup. That's their average, not a guarantee.

**How 4C House uses it:**
- This is our strongest selling point. Andromeda rewards a high volume of distinct creative, which is exactly what our AI content engine makes cheaply.
- Pitch it as: "Meta now wants 10–20 different ads a month. We make them."
- Package idea: a **Creative Refresh plan** of 12 distinct concepts per month, rotated every 2–4 weeks.
- For our own lead gen: use a higher-intent instant form, send leads to WhatsApp, and log lead stages in a Google Sheet. Feeding them back through CAPI comes later (see 5).

## 3. Google Ads

**What it is:** Search, Performance Max, Demand Gen, YouTube, keywords, bidding and the newer AI Max for Search.

**Best practice now:**
- **Set up conversion tracking first.** Smart Bidding and AI Max depend on it.
- **AI Max for Search** expands matching beyond your keywords and writes ad copy from your landing page.
  - The page's H1 and copy become your ads, so write them like ads.
  - Test it as a 50/50 experiment on your best non-brand campaign for 4–6 weeks. Don't touch it for the first 2 weeks.
- **Use a three-part structure:**
  - Performance Max for reach;
  - AI Max Search for high intent;
  - Demand Gen for awareness.
  - Add your core Search keywords as negatives in PMax so the campaigns don't compete.
- **Review search terms every 1–2 weeks** and keep an account-level negative list. Small budgets burn fastest on junk searches.
- **Watch the dates:** sources mention Dynamic Search Ads being folded into AI Max (migration from Sep 2026, DSA sunset around Feb 2027). Check this in Google Ads Help.

**How 4C House uses it:**
- Landing-page copy is now ad copy, which links straight to our website work: "We write the page so Google's AI writes good ads from it."
- For our own account: one Search campaign on high-intent Dubai keywords ("AI content agency Dubai", "social media content packages UAE", "restaurant food content Dubai"). Exact and phrase match only, a tight negative list, budget-capped.

## 4. AI marketing (strategy with ChatGPT/Claude)

**What it is:** Using LLMs for research, personas, positioning, ad copy, planning and reporting.

**Best practice now:**
- **Feed the AI real data**, not vague prompts: CRM exports, reviews, sales-call notes, top ads.
- Personas brainstormed from guesses go stale. Ones built from data hold up.
- Run the same data through two models and keep the insights both find.
- **AI drafts, humans pick.** Generate about 20 copy variants, choose 3, edit them for brand voice, then test.
- Build AI into every step of the workflow, not as a one-off trick.

**How 4C House uses it:**
- We already do this, so make it visible. Use a "voice of customer" step in every client onboarding: paste their Google reviews, DMs and FAQs, and pull out pains, desires and objections. These become the hooks for the creative.
- **Content:** a "How we use AI without the slop" behind-the-scenes series, which fits our brand line.

## 5. Analytics, tracking and reporting

**What it is:** GA4, Google Tag Manager, pixels, Conversions API, UTMs and dashboards.

**Best practice now:**
- **GA4:** "conversions" are now called **key events**.
  - Name events in snake_case, e.g. `generate_lead`, `whatsapp_click`, `form_submit`.
  - Put the details in parameters, not in the event name.
  - Avoid reserved names; GA4 drops those events silently.
- **UTMs:**
  - Keep one naming sheet and always use lowercase.
  - Use the pattern `utm_source=instagram&utm_medium=paid_social&utm_campaign=2026-12_tasty-stop`.
  - Tag only links that come in from outside the site, never internal ones.
- **Setup order for a small business:**
  1. a clean client-side setup;
  2. Google **enhanced conversions** and **Consent Mode v2** through a Google-certified consent tool (all four signals: ad_storage, ad_user_data, ad_personalization, analytics_storage);
  3. **Meta Conversions API**;
  4. server-side GTM, only once spend justifies it.
- **Deduplication:** give the browser event and the server event the same event ID, so each lead or sale counts once.
- **Check everything:** use Tag Assistant and Meta's Events Manager, and reconcile against real leads or orders weekly.

**How 4C House uses it:**
- Add a "tracking baseline" line to `docs/website-launch-checklist.md`:
  - GA4 key events for WhatsApp click, form submit and phone click;
  - UTM sheet;
  - Meta pixel plus CAPI where a client runs Meta ads.
- Sell it as a fixed-price **Tracking Setup** add-on to website packages.

## 6. Fix your marketing (audits)

**What it is:** A structured review to find why marketing underperforms.

**Best practice now:** Audit in this order, because each layer depends on the one before it:
1. **Tracking:** are conversions firing and matching the real leads or sales?
2. **Offer and funnel:** does the offer match intent? Is the call to action clear? Does the landing page match the ad?
3. **Creative:**
   - check CTR and CPA by creative;
   - a falling CTR on unchanged ads means fatigue;
   - look at creative diversity (see 2).
4. **Structure and budget:** check campaign overlap, spread-thin budgets and the negative lists.
5. End with 1–3 findings per area, scored by **ICE** (Impact, Confidence, Ease), as a prioritised action list.

**How 4C House uses it:**
- Make this a **free 15-minute "Content & Ads Health Check"** lead magnet.
- Deliver it as a one-page Looker Studio or Sheets report with the top 3 fixes. The usual top fix will be "you need more distinct creative", which leads into the package.

## 7. Media planning and strategy

**What it is:** Choosing channels, splitting budget, setting KPIs per stage, and testing.

**Best practice now:**
- **Paid social** does most of the early and middle-funnel work. **Paid search** catches demand at the end.
- A common split within paid social is 60 / 30 / 10 across prospecting, retargeting and closing.
- Keep **5–10% as a test-and-learn budget**, with a written hypothesis and an end date.
- Give a channel **4–8 weeks** of spend before judging it. Review budgets quarterly.
- **Incrementality:**
  - Google expanded Conversion Lift tests to eligible Search and PMax advertisers in Oct 2026.
  - Don't cut a channel because of one weak lift study.

**How 4C House uses it:**
- Write a simple one-page media plan template for client proposals:
  - goal and KPI;
  - max CPL;
  - monthly budget split by channel and funnel stage;
  - test slot;
  - review dates.
- Most SMB clients only need Meta plus Google Search, with content support.

## 8–11. Programmatic (intro, DV360, CM360, DMP)

**What it is:** Automated buying of display, video and CTV ads across many sites.
- **DSP** (buyer's tool, e.g. DV360, The Trade Desk): decides which impressions to buy and at what price.
- **SSP:** the publisher's side, which sells the inventory.
- **Ad exchange:** runs a real-time auction for each impression as the page loads.
- **Ad server** (e.g. CM360): delivers and tracks the winning ad.
- **DMP/CDP:** stores audience data. The industry is moving to first-party data as third-party cookies fade.

**How 4C House uses it:**
- Learn the vocabulary so we can talk to larger clients and agencies, but don't sell programmatic.
- DV360 needs big budgets and usually an agency seat. Our SMB clients are better served by Meta and Google.
- If a larger client runs programmatic, we supply the creative: display banners, video cutdowns and CTV spots from the motion workflow.

## 12. Career and interview prep, templates and SOPs

Interview prep isn't relevant to us. The templates are useful, and we should build our own:
- a Google Ads optimisation checklist (weekly: search terms, negatives, budget pacing, conversion health);
- a strategy one-pager (see 7);
- a project tracker.

These can go in `docs/` as we build them.

---

## 30-day action list for 4C House

1. **Week 1:**
   - Add UTMs to every link in our IG/LinkedIn/TikTok bios and posts.
   - Set up GA4 key events (`whatsapp_click`, `generate_lead`) on 4chouse.com.
   - Add the tracking baseline to the launch checklist.
2. **Week 2:** Build the free "Content & Ads Health Check" offer and its one-page report template.
3. **Week 3:** Pitch the Creative Refresh package (12 distinct concepts per month) using the Andromeda argument. Use the Tasty Stop reel as a sample.
4. **Week 4:** Launch the "Marketing math in 30 seconds" reel series (one metric per reel, code-only motion, zero credits). It turns this research into content.

## Sources

- Meta creative and Andromeda:
  - [Blackbox Social](https://blackboxsocialmedia.com/post/meta-ads-creative-strategy-2026)
  - [Jetfuel](https://jetfuel.agency/metas-2026-algorithm-update-what-andromeda-changed-and-how-to-adapt-your-ads/)
  - [Soku](https://soku.ai/blog/meta-andromeda)
  - [AdRiseLab](https://adriselab.com/blog/meta-advantage-plus-creative-best-practices-2026)
  - [LP Agency](https://lp.agency/blog/the-2026-paid-social-playbook)
- Meta lead ads and CRM:
  - [Meta developer docs: Conversions API for CRM](https://developers.facebook.com/docs/marketing-api/conversions-api/conversion-leads-integration)
  - [Meta CRM FAQ](https://developers.facebook.com/documentation/ads-commerce/conversions-api/conversion-leads-integration/faq)
  - [Zapier](https://zapier.com/blog/facebook-lead-ads-best-practices)
  - [respond.io](https://respond.io/blog/how-to-improve-meta-lead-quality)
- Google AI Max and PMax:
  - [George Tsiros](https://georgetsiros.gr/blog/ai-max-for-search-campaigns-guide)
  - [Search Engine Land](https://searchengineland.com/beyond-keywords-mastering-ai-driven-campaigns-465960)
  - [Two Squares](https://twosquares.co.uk/blog/performance-max-vs-ai-max)
  - [MediaPlus](https://mediaplus.com.sg/google-performance-max-and-ai-max/)
- Tracking:
  - [Weber Media](https://www.weber-media.com/en/insights/tracking-setup-ga4-gtm-meta)
  - [Growthspree](https://www.growthspreeofficial.com/blogs/google-ads-consent-mode-v2-enhanced-conversions-b2b-2026)
  - [ADSRUNNER](https://www.adsrunner.com/insights/server-side-tracking-conversions-api-2026-setup)
  - [CMSWire on key events](https://www.cmswire.com/digital-marketing/ga4-renames-conversions-to-key-events-what-it-means-for-marketers/)
  - [Bounteous on event naming](https://www.bounteous.com/insights/2021/01/28/event-naming-considerations-google-analytics-4-properties/)
  - [Loves Data on UTMs](https://www.lovesdata.com/blog/2012/analytics-campaign-tagging)
- Media planning:
  - [Hallam](https://hallam.agency/blog/budgeting-for-paid-media-in-2026-a-practical-guide-for-cmos/)
  - [Seer Interactive](https://www.seerinteractive.com/insights/cross-channel-measurement-paid-media-budget-allocation)
  - [Search Engine Journal](https://www.searchenginejournal.com/why-incrementality-testing-alone-wont-fix-your-paid-media-budget-the-missing-metric/487679/)
  - [FitSmallBusiness on Conversion Lift](https://fitsmallbusiness.com/smb-news/ai-marketing-budget-checks/)
- Audits:
  - [Smart Insights RACE checklist](https://www.smartinsights.com/digital-marketing-strategy/digital-strategy-development/the-race-digital-marketing-audit-checklist/)
  - [RB](https://www.rb.com.au/blog/digital-marketing-audit/)
- AI marketing:
  - [CXL on AI customer avatars](https://cxl.com/blog/build-customer-avatars-with-ai/)
  - [Madgicx](https://madgicx.com/blog/ai-marketing-strategy)
- Programmatic:
  - [Yahoo DSP guide](https://www.yahooinc.com/blog/how-does-a-demand-side-platform-work-a-beginners-guide)
  - [Basis](https://basis.com/blog/programmatic-101-dsps-explained)
  - [Salesforce](https://www.salesforce.com/marketing/programmatic-advertising/)
