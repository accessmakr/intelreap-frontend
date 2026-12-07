# Data files in docs/data (what each one is)

These files are working data, not site content. `/docs/*` is redirected to the 404 page in `netlify.toml`, so none of this is served publicly.

| File | What it is | Range / date | Caveats |
|---|---|---|---|
| `gsc-export-2026-10-30.txt` | Search Console Top pages and Top queries, the `All_keywords.txt` the owner uploaded | 2026-07-31 to 2026-10-30 | Top 500 queries only, no page-to-query mapping. Summarised in `docs/GSC-FINDINGS.md` |
| `gsc-queries-2026-11-06_to_2026-12-03.txt` | Search Console Performance export, queries tab, exactly as uploaded (`Performance_20261205_073659.txt`) | 2026-11-06 to 2026-12-03 (28 days) | Totals in header: 217 clicks, 40.5K impressions, CTR 0.5%, position 10.9. The list shows about 1,000 queries and about 13.2K impressions: Search Console hides the rest. No page-to-query mapping. Covers only the OLD speed-fluctuation page |
| `gsc-pages-2026-11-06_to_2026-12-03.tsv` | Search Console Top pages for the same window, transcribed from the owner's paste (54 of 54 rows; clicks sum to 217, matching the report) | same 28 days | Rows with `#fragment` are Google's jump-to-section links, counted separately, so summing impressions overcounts. This is the baseline for A4 (rebuilt 2026-12-05) |
| `ahrefs-organic-positions-2026-12-05.tsv` | Ahrefs Site Explorer organic positions, All locations, 188 rows, transcribed from the owner's paste (100 + 88, counts checked) | report date 2026-12-05 | Ahrefs figures are modelled estimates; Search Console is the measured source. The country column was not pasted, so repeated keywords look like per-country rows: never add volumes or est. traffic across rows. Only 7 URLs appear: slow DNS, VPN concentrator, WebRTC, reverse IP, Two-ISPs, VPN and MAC, router IP |
| `gsc-queries-vpn-passthrough-2026-09-05_to_2026-12-04.tsv` | Search Console top queries for the VPN passthrough topic, 26 rows transcribed from the owner's paste (26 of 26) | 3 months to 2026-12-04 | 281 impressions, 0 clicks. Top five queries match the October export exactly; 12 queries are new, all single-impression long tail. The 28-day window (6 Nov to 3 Dec) shows 0 passthrough queries in its top ~1000 and only 4 page impressions |
| `gsc-queries-device-fingerprinting-2026-03-16_to_2026-12-05.tsv` | Search Console top queries for the device fingerprinting topic (looks page-filtered), 64 rows transcribed from the owner's paste (64 of 64) | 2026-03-16 to 2026-12-05 | 416 impressions, 0 clicks. Includes misspellings, VPN-detection phrases and long AI-style questions about fraud tooling. Not the same range as the 28-day export, so do not add them together |
| `page-dates.json`, `related-pages.json` | Single sources for dates and related reading | n/a | See HANDOFF |

Semrush: no raw export is in the repo. The captured keyword volumes live in `docs/keyword-map-v2.md` and `docs/SEMRUSH-SEEDS.md`. Part 2 of the former agent's session reported the Semrush account out of API units.

Known mismatch, not explained: for the query "how to fix slow dns lookup" Ahrefs lists volumes of thousands and est. traffic of hundreds, while Search Console shows 79 impressions at position 23.3 in the 28-day window. Treat Ahrefs volumes as directional only.
