# 4chouse.com against the launch checklist (13 Dec 2026)

Checked against the **live site** (https://4chouse.com) as well as the repo. Live HTML matches the repo, except for the changes Netlify makes itself (noted below).

✅ pass · ⚠️ gap · 👤 needs Kunal · — not applicable

**Could not run this time:**
- The PageSpeed API hit its daily quota.
- Local Lighthouse wasn't run.
- 👤 Run https://pagespeed.web.dev/ on 4chouse.com (mobile and desktop) and send me the scores.

## Phase 1: Crawlable foundation
| Item | Result |
|---|---|
| Real HTML in view-source | ✅ Static HTML. All text is in the source. |
| robots.txt | ✅ 200, `Allow: /`, sitemap line. |
| No stray noindex | ✅ Only on the 404 page. No X-Robots-Tag header. |
| One domain version (https, non-www) | ✅ http://4chouse.com and https://www both reach https://4chouse.com/ in one 301. |
| No redirect chains | ⚠️ http://www.4chouse.com takes 2 hops (http://www → https://www → apex). Netlify does this itself. It's minor, and Google follows it fine. |
| Canonical tags | ⚠️ The canonical and sitemap say `/privacy.html`. But Netlify's "Pretty URLs" setting rewrites the live footer and form links to `/privacy`, and both URLs return 200. Pick one; see fix 2. |
| No broken links; custom 404 | ✅ No broken local links or anchors. Unknown URLs get the branded 404. |
| sitemap.xml | ⚠️ Valid, but lastmod is still 2026-11-17 even though the home page changed on 22 Nov. |

## Phase 2: On-page structure
| Item | Result |
|---|---|
| Title 50–60 chars | ✅ 54: "4C House of Advertising \| Your content engine in Dubai". |
| Meta description 140–160 | ✅ 147. |
| One H1, logical headings | ✅ One H1, no skipped levels. |
| Alt text | ✅ Images have alt text. Decorative SVGs are hidden from screen readers. |
| Organization schema | ✅ ProfessionalService with licence 533880, phone, email and Dubai. ⚠️ `sameAs` still lists Instagram only; LinkedIn is missing (carried over from 16 Nov). |
| FAQPage schema | ✅ 7 in the schema, 7 on the page. |
| WebSite schema | ✅ |
| `lang` | ✅ `en`. |

## Phase 3: Speed and stability
| Item | Result |
|---|---|
| Core Web Vitals | 👤 Not measured today (see above). The last live score was 100/100/100/100 in early November. |
| Images | ✅ WebP gallery. Frames reserve space with `aspect-ratio`. The OG image is 113 KB, 1200×630. |
| Caching | ✅ HTML `max-age=0`, assets cached for 30 days. |
| Third-party JS | ⚠️ Netlify injects its "HUD" script (`/.netlify/scripts/hud`, about 36 KB) into the live page. It's a preview/feedback toolbar the public never needs. Turn it off: Netlify → Site configuration → Build & deploy → Post processing / Collaboration → Netlify Drawer / Deploy previews toolbar. |
| Security headers | ✅ HSTS, CSP, nosniff, X-Frame-Options, Referrer-Policy, Permissions-Policy and COOP are all present. |
| Phone layout (iPhone 13 emulation) | ✅ No sideways page scroll. The hero renders well. ⚠️ The cookie banner covers the bottom half of the first screen on phones, including the WhatsApp button, until it is dismissed. |

## Accessibility (axe-core, phone and desktop)
| Item | Result |
|---|---|
| Desktop | ✅ No violations. |
| Phone: serious | ⚠️ `scrollable-region-focusable`: keyboard users can't reach the sideways reel row (`.reel-row`). Fix: `tabindex="0"` plus an `aria-label`. |
| Phone: moderate | ⚠️ `region`: the floating WhatsApp button sits outside any landmark. It's minor and common for floating buttons; it could be moved inside `<main>` or a `<aside aria-label>`. |
| Tap targets | ✅ Only inline text links are small, and those are exempt. |

## Phase 4: Sharing and branding
| Item | Result |
|---|---|
| Open Graph and Twitter card | ✅ Complete. |
| Favicons and manifest | ✅ All return 200. |

## Phase 5 and 6
| Item | Result |
|---|---|
| Search Console / Bing / GA4 | 👤 Unchanged since 16 Nov. Resubmit the sitemap after the next deploy. |
| Author bio LinkedIn | ⚠️ Still missing. Send the URL. |
| target=_blank links | ✅ All have `rel="noopener"`. |

## Extra: Google Modern Web Guidance legacy-scan
✅ Ran on index, privacy and 404. 1 finding: `custom-text-decorations` at index.html:334. It's a false positive (a mobile-nav list separator, which the guide's Drop rule excludes).

## Fix list
Fixes 1, 2, 4 and 6 were made on 13 Dec, approved by Kunal. Re-check afterwards: axe on phone found 0 serious issues; the cookie banner on phones is 132 px tall; legacy-scan was unchanged. 👤 Deploy `4chouse-site-2026-12-13.zip`, then resubmit the sitemap in Search Console.

1. Make the reel row keyboard-focusable (accessibility, serious).
2. Settle the privacy URL: use `/privacy` in the canonical, sitemap and links (it matches Netlify Pretty URLs).
3. Turn off the Netlify HUD script in Netlify settings (Kunal, no code change).
4. Update sitemap lastmod.
5. Add LinkedIn to `sameAs` and the founder bio (needs the URL).
6. Make the cookie banner a slim bottom bar on phones so the hero CTA stays visible.
7. The http://www 2-hop chain: optional. A `_redirects` rule `http://www.4chouse.com/* https://4chouse.com/:splat 301!` makes it one hop.
