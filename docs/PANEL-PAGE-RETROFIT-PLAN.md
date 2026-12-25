# Panel page retrofit plan (the 13 deep-dive pages)

Status: DRAFT for owner approval. Written 2026-12-07 from the repo, the saved outlines for pages 1 to 3 and the Nov to Dec 2026 work log.
Companion to `docs/BLUEPRINT.md` (page roles), `docs/DECISIONS.md` (4, 11, 14, 16, 31, 32) and `docs/QUALITY-QUEUE.md` section 2 (standard).

## 1. What these pages are

The 13 pages under `/intelligence/` each hold one live panel (a canvas) and the text around it. They stay **tool-pointer pages**, not articles (DECISIONS 4). The retrofit improves only the **explanation sections around the panel**, so they are accurate, robust and clean. It never changes the panel.

The same panel markup, ids and script also sit on the homepage, so any change to a panel row appears in both places. This plan therefore changes no panel row.

## 2. Hard rules (the owner's, plus what the code requires)

1. **285 data points stay.** The homepage states 285 data points. No row is removed, merged or added without changing that number everywhere, and only on the owner's word.
2. **Labels stay.** Every row label and canvas header is translated into 24 languages through keys (`canvasN.params.*` in `assets/js/i18n/translations/`). A label is never renamed, and its row never removed, to make text easier to write. If a row does not deliver what its label says, the **data behind it is fixed** and the label is kept.
3. **Values.** Values such as PASS or FAIL are translated through `assets/js/i18n/value-translator.js` (English text to key). A value the translator does not know shows in English. A data fix reuses an existing translated value wherever one fits. A genuinely new value (for example reverse DNS "No record", or a real BGP status) is added to the translator **with all 24 translations in the same change**; there is no English-only fallback (owner, 2026-12-07).
4. **Page text is English only today.** Checked 2026-12-07: the explanation entries and FAQ answers on the panel pages carry no translation keys (FAQ blocks: 0 of 7 and 0 of 4 on pages 1 and 3). Rewriting them cannot break a translation. Translating them is a separate decision for the owner.
5. **No provider or third-party service names in visible text** (owner, Nov 14). Required credits stay: the MaxMind sentence on About, Methodology and Privacy, and the OpenStreetMap credit on the map.
6. **Dates.** Follow the repo rule (DECISIONS 31, owner decision 2026-12-05 lifting the earlier no-bump instruction): a real content rewrite sets the page's `modified` to the real day in `docs/data/page-dates.json`, then `apply_dates.py`, `generate-routes.js` and `verify_dates.py` (0 problems). Cosmetic or site-wide changes (styling, scripts, panel behavior) leave dates alone. Never type dates by hand.
7. **No frequent backend calls.** The Worker's free plan has a daily request limit. Nothing in this plan adds a timer or a per-visit request.
8. **Nothing is pushed to `main` without the owner's approval of the exact change.** Work goes on a review branch, with a rollback tag before each merge and a live check of `ads.txt` and the AdSense meta tag after it (HANDOFF AdSense rules).
9. **Show first, build second.** For each page: audit, outline for approval, build, test, show, merge on the owner's word. One page at a time.

## 3. The page template (from pages 1 and 2)

| # | Block | Rule |
|---|---|---|
| 1 | Hero eyebrow | "Deep dive · Panel N of 13"; title unchanged |
| 2 | At a glance | One short paragraph under the hero (about 55 words): what the panel measures and the main limit. Plain claim, no hedging stack |
| 3 | Understanding Every Signal | One entry per row or row group. **Every row label appears by name** (coverage test). Each entry says how the value is produced: measured in the browser, looked up, classified, or derived. Conditional rows are explained too |
| 4 | `live-network` | Retrofitted 2026-12-12 on review branch `page-live-network` (not merged): template blocks, every row explained from the code. Code fixes in the same branch: the first latency reading no longer includes connection setup (one uncounted warm-up request), the Stability Index measures variation against at least 50 ms, and the panel header now shows a score from this panel's own readings instead of repeating panel 1's route score | Merge, then verify on a phone |
| 5 | Worked examples table | Only where a table teaches (points, ranges, typical results). Every number follows the real formula in the code |
| 6 | FAQ | 4 existing questions corrected, 3 added (about 7). The FAQPage structured data matches the visible text exactly. Pages without FAQPage data (Device, Graphics, Security, Capability) get it |
| 7 | `security` | Retrofitted 2026-12-16 on review branch `page-security` (not merged): template blocks, all 24 rows explained from the code, FAQ with schema (the page had none). Code fixes in the same branch: WebRTC IP Match shows the real comparison from the VPN engine (it was fixed at Unknown); Third-Party Cookies follows the browser default (Safari, iPhone browsers, Brave and Firefox read Blocked; it was Likely Enabled everywhere); IndexedDB Access opens a real test database; Referrer Policy and Content Security Policy are read from the page's own response headers with one same-origin HEAD request (they read Not Set and Not Detectable even though the site sends a referrer policy); the Security Score no longer gives points for allowing cookies and storage and leaves permissions a browser cannot report out of both sides. Tests: `node scripts/test-security-signals.js` (13 cases) | Merge, then verify on a phone |
| 8 | `capability` | Retrofitted 2026-12-17 on review branch `page-capability` (not merged): template blocks, all 7 rows and the grid explained from the code, FAQ with schema (the page had none). Code fixes in the same branch: the grid now shows all 58 capabilities the engine reports (it showed 28 while the page promised 56) and the count reads X of 58; WASM SIMD is tested with a real SIMD module (the old empty-module test said Yes in every browser with WebAssembly); WebAssembly Threads and SharedArrayBuffer report browser support, not the cross-origin-isolation of the page; the fake Web Share Target check is removed; storage usage of 0 MB shows 0 MB; the hub card and page say 58. Tests: `node scripts/test-capability-signals.js` (11 cases, includes a check that the grid and engine list the same capabilities) | Merge, then verify on a phone |
| 9 | `performance` | Retrofitted 2026-12-17 on review branch `page-performance` (not merged): template blocks, all 25 rows explained from the code. Code fixes in the same branch (found by running the engine against a real HTTPS server in Chromium): Time To First Byte is the standard navigation-start-to-first-byte value (it was identical to Request Time); TCP Connection no longer includes the TLS handshake (both showed the same interval); Resource Fetch Time is the sub-resource loading window (it was the HTML document's fetch time); stylesheet, font and image counts classify by file type (a CSS-loaded font or background image was counted as a stylesheet and fonts as 0); Page Weight includes the HTML document; Cache Hit Rate ignores resources whose size is hidden; the TLS row says Reused connection on an HTTPS page with no handshake instead of N/A (HTTP). The header score is unchanged: its server-wait part still uses Request Time. Percentile Rating and Runtime Score are described honestly (fixed cut-offs; a loop that scores 100 on almost every device). Tests: `node scripts/test-performance-signals.js` (10 cases from real browser timings) | Merge, then verify on a phone |

Not part of the template: new panel rows, renamed labels, new timers, new third-party calls, long article-style sections.

## 4. Process for each page

1. **Read structure.** The page, the shared panel script, the engine behind each row, and the backend code that produces the data.
2. **Row ledger.** For every row: label key, what produces the value, and whether it is measured, looked up, classified, derived or constant. Mark every row whose label promises more than the data delivers.
3. **Data fixes first, where the text would otherwise be false.** Fix the logic behind the row, keep the label and the row (rule 2). Test the fix against real backend code and realistic inputs. Record it in the backend `docs/HANDOFF.md` in the same commit.
4. **Outline for approval.** One document per page: findings, what changes, draft text. Nothing is built until the owner approves it.
5. **Build on a review branch.** Edit the page and, only if needed, the panel's explanation hooks. Panel labels and row ids are untouched.
6. **Checks (all must pass).**
   - Every panel row label is named in the page text (coverage test).
   - FAQ structured data equals the visible FAQ.
   - All links resolve; no duplicate ids; no console errors; the panel still fills with data.
   - No provider names in visible text; no affiliate wording.
   - `python3 scripts/content/verify_dates.py` shows 0 problems and no date file changed (rule 6).
   - Real-browser render (Playwright Chromium at `/opt/pw-browsers`, Pixel 7 profile) at 320, 360, 412, 540 and 1024 px: no sideways scroll, nothing clipped. The homepage twin panel is checked too.
   - Route automation (sitemap and `pages.json`) would commit nothing.
7. **Merge on the owner's word.** Fetch `main`, tag `pre-release-<page>`, merge, push, then check `ads.txt` and the AdSense tag live.
8. **Update the ledger** in section 6 and `docs/CONTENT-PLAN.md`.

## 5. Data fixes that belong to pages (all label-preserving)

| Fix | Panel / page | Row and label | Note |
|---|---|---|---|
| Language Match: accept a country in the exact-match list or the base-language list | 3 | Language Match | `en-US` in Nigeria, Ghana, Kenya, India and South Africa is wrongly a mismatch; adds 10 risk points and a flag |
| Tor check: replace the "tor" substring with an exit-relay list | 3 | TOR Exit Node Detected | 986 of 74,405 network owner names contain "tor"; a match adds 90 points. List fetched by a GitHub Actions run, checked into a data file, not looked up per visit |
| Reverse DNS | 3 | Reverse DNS Match | Currently the fixed text "Not Checked". Needs a definition of the three outcomes and, for "no record", an existing or new translated value (rule 3) |
| Fraud and Abuse | 3 | Fraud Score, Abuse Score | **Both rows stay** (owner, 2026-12-07); neither is relabelled or removed. They are derived from the risk total (abuse is 70% of it). Keep them derived and say so plainly on the page, unless a free real source is found; paid sources are declined |
| BGP Route Status, Announcement Status, Upstream, Peering | 1 | same labels | "active" and "announced" are constants; the panel score adds a fixed 10 for "active", so a real value lowers every Network score a little. Show the owner the before and after first |
| IPv6 Leak Detected | 13 | IPv6 Leak Detected | Shows "Yes" for any IPv6 connection. Fix the logic (only meaningful with a VPN or proxy); keep the label |
| Data Source | 2 | Data Source | Says "Local database" even when the place came from the network edge. Use the `locationSource` field |

Already done and merged (2026-11 to 12): real Address Block (page 1), the WebRTC Match comparison (page 3), Cloudflare city fallback (page 2), map zoom to the accuracy circle, identity sentence rebuilt after the other address, Live Network redraw, GPU name, "Android 14 14", route diagram labels, "Route Health" label.

## 6. Status of the 13 pages

| # | Page | State | Next |
|---|---|---|---|
| 1 | `network-route` | Retrofitted and merged 2026-11-21 (`c1c2a38`, `6929721`); labels restored 2026-12-01, nine sentences restored 2026-12-02 | Text refresh after the BGP fix; Address Block is now real |
| 2 | `network-identity` | Retrofitted and merged 2026-11-23 (`cb0e451`); labels and VPN panel restored | Text refresh: location order, Other Address rows, Data Source |
| 3 | `vpn-proxy` | Retrofitted 2026-12-12 on review branch `page-vpn-proxy` (not merged): template blocks, every row named, text matches the code; backend row fixes on `fix-page3-signals` (not merged) | Merge backend, then frontend, then verify on a phone |
| 4 | `live-network` | Not started | Audit |
| 5 | `device` | Retrofitted 2026-12-14 on review branch `page-device` (not merged): template blocks, all 26 rows explained from the code, FAQ with schema (the page had none). Code fixes in the same branch: Touch, Vibration and Orientation Support no longer read Yes on desktops without a touch screen; the CPU core score is a ladder (11 and 14 cores no longer score 4 points); unknown RAM no longer invents 15 points or forces the Low tier; Chrome's decoy brand name is filtered by pattern; macOS and Windows naming no longer claims Catalina or Windows 10 for Safari and Firefox; Device Brand shows the maker with the model code | Merge, then verify on a phone |
| 6 | `graphics` | Retrofitted 2026-12-15 on review branch `page-graphics` (not merged): template blocks, all 24 rows explained from the code, WebGPU status updated to late 2026, FAQ with schema (the page had none). Code fixes in the same branch: Hardware Acceleration is judged from the renderer name as well as the vendor (software renderers such as SwiftShader no longer read Enabled); Depth Textures, Multiple Draw Buffers, Instanced Rendering and Float Textures read Yes on WebGL 2, where they are built in; vendor names are matched as whole words (Intel, Microsoft, Broadcom, Vivante and Imagination no longer read AMD; Advanced Micro Devices reads AMD); WebGPU rows show a dash instead of Unknown; older Chrome strings such as ANGLE (NVIDIA GeForce GTX 1050 Ti, OpenGL 4.5) are named correctly. Checked against about 750 real renderer strings from public fingerprint data; `node scripts/test-graphics-names.js` keeps 23 of them as a regression test | Merge, then verify on a phone |
| 7 | `security` | Not started | Audit; add FAQPage data |
| 8 | `capability` | Not started | Audit; add FAQPage data |
| 9 | `performance` | Not started | Audit |
| 10 | `rendering-speed` | Retrofitted 2026-12-19 on review branch `page-rendering-speed` (not merged): template blocks, all 29 rows explained from the code. Code fixes in the same branch (found by running the engine's own functions in Chromium): the panel and the scan no longer wait up to 15 seconds for INP and FID (it appeared after 16 s, now 5.7 s) and both update when the visitor interacts; INP counts real interactions only; Time To First Byte is the standard value; CSS Animation measured one frame and could report -400 FPS, now it averages about half a second of frame gaps; the Event Loop test used timers that browsers hold to 4 ms, now it uses a message channel; both wait for the browser to be idle so they do not measure the scan itself; the Canvas test includes the flush; the Vs. rows say above or below (score difference) and the page states that the reference scores 55, 78 and 95 and the percentile cut-offs are IntelReap's own, not measured. Missing vitals read Needs interaction or Not supported instead of Unknown. Tests: `node scripts/test-speed-signals.js` (14 cases) | Merge, then verify on a phone |
| 11 | `scoreboard` | Retrofitted 2026-12-20 on review branch `page-scoreboard` (not merged): template blocks, all 14 rows and the global score explained from the code, with the real weights. The old page listed weights that added up to 104 (Network 12, Privacy 12, Performance 12, Identity 8) and health bands (Good 75, Fair 55) that did not match the code (Network 15, Identity 5, Privacy 10, Performance 10; Excellent 90, Healthy 70, Fair 50, Poor 30). Code fixes in the same branch: Privacy Score no longer invents 50 when the VPN engine has no result (it is left out); the Identity Score counts a dual-stack device's IPv6 address even when IPv4 is shown first; a measured 0 counts for the strongest and weakest area and shows as 0/100; no area is called Unknown when nothing was measured; Critical Flags and Warnings on the Scoreboard, AI summary and report leave out events about the scan itself (failed requests, a script that did not load), which showed as 5 critical flags in a test with nothing wrong (the Live Feed still counts everything); the report prints a dash instead of null. A test checks that the page's weights equal the configuration: `node scripts/test-scoreboard-signals.js` (11 cases). Open decision: the BGP part of the Network Score (10 points) is the same for every address because the backend always reports active | Merge, then verify on a phone |
| 12 | `live-feed` | Retrofitted 2026-12-25 on review branch `page-live-feed` (not merged): template blocks, all 10 rows, the feed lines and the scan phases explained from the code. The old page described a six-phase sequence, a severity color rule, Backend Health as Healthy or Unhealthy and API calls as exactly two or three, none of which matched the code. Code fixes in the same branch: (1) the IP lookup starts at the beginning of the scan and runs alongside Phase 1 instead of waiting for every browser engine; measured with the real backend, Network Route fills in at 1.2 s (was 8.1 s), Network Identity at 1.7 s (was 8.0 s), the VPN panel at 6.4 s (was 8.7 s); (2) feed lines are built as plain text (a log message containing HTML was interpreted and a script ran); (3) the table rows follow the real event count (they were drawn once at the end of the scan: 93 shown against 111 real); (4) Summary Source records On-device and Summary Last Updated shows; (5) a missing chart or map library is reported once, not on every 2-second retry; (6) a 1-second countdown timer that updated an element no page contains is removed, and the 60-second summary refresh skips hidden tabs and no longer adds a line each cycle; (7) the first backend check says established, not restored. Tests: `node scripts/test-livefeed-signals.js` (6 cases) | Merge, then verify on a phone |
| 13 | `fingerprinting` | Not started | Audit |

## 7. Known issues to confirm at each audit

From the Nov 2026 diagnosis and later changes. Each is re-verified in the page's own audit before any text is written.

- **1:** header 56 versus row "Route Health" 55 should be explained; BGP wording ("expected state"); Address Block now the real network block; upstream and peering are estimates.
- **2:** entries should cover the Other Address rows, the location order (local database, then the network edge for the connecting address), and Data Source.
- **3:** the page describes Tor and reverse DNS detection that does not exist; VPN detection matches only 15 named providers; Proxy is overstated; WebRTC Match is now a real comparison; the points table must match the engine.
- **4:** says "updated continuously", but readings are every 3 seconds for the first 3 minutes, then every 10 minutes; "Connection Quality" is the tenth row.
- **6, 5:** GPU name and Android version fixes are live; confirm the text matches.
- **7:** the Security score is now scaled to 100 and HTTPS and secure context are separate checks; the WebRTC row checks only private LAN addresses.
- **9, 10:** TTFB now counts only in Performance, and CLS now counts in Speed; check the text.
- **11:** nine weighted parts; a measured zero now counts in the average.
- **13:** "51 live signals" against 50 rows; the first visual is an IP map; the GPS comparison is a tap-only button; meta description is 248 characters.

## 8. Order of work

1. Page 3 data fixes (Language, Tor, reverse DNS, Fraud and Abuse decision), then page 3 outline, build and merge.
2. BGP data fix (after the owner has seen the score change), then the page 1 text refresh. Page 2 text refresh with it.
3. Pages 4 to 13 in number order, unless the owner picks another order.

## 9. Owner decisions needed

1. Dates on retrofit commits: decided 2026-12-05, follow DECISIONS 31 (real content rewrite sets the real day).
2. Fraud and Abuse: both rows stay. Open only whether a free real source exists; otherwise they stay derived and the page says so.
3. Reverse DNS: is "no record" its own result? If yes, it needs 24 translations in the same change.
4. BGP: accept the small Network score drop for real data?
5. Translate the panel pages' explanation text later, or keep English only?
