# Research record: what-is-a-latency-test (S3)

## Mapped queries and where they are answered
| Query | Source | Section |
|---|---|---|
| what is a latency test (18,100) | keyword map | how, quick answer |
| am i online now (90) | keyword map | online |
| monitor network latency / latency monitoring | Search Console Nov | watch (Monitor button) |
| monitor jitter real time | Search Console Nov | watch |
| reverse ping lookup / ping an ip address | Search Console Nov | read |

## Leading pages read in full, and the gaps they exposed
| Page | They cover | Added here |
|---|---|---|
| testriq.com/blog/post/what-is-a-latency-test | latency vs response and load time, percentiles, causes | terms (load time) |
| livescience.com/latency | ping output, satellite delay | read, types |
| techtarget.com/whatis/definition/latency | distance and medium, traceroute | types, trace |
Not adopted: application, API and database latency testing (different reader); percentiles (20 readings are too few).

## Cited pages opened
| URL | Supports |
|---|---|
| https://data.fcc.gov/download/measuring-broadband-america/2022/2022-Fixed-Measuring-Broadband-America-Report.pdf | idle latency fibre 7-13, cable 12-22, DSL 22-36 ms (Sept-Oct 2021) |
| https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ping | /n default 4, 32 bytes, 4 s timeout, sample reply (opened in its sv-se translation) |
| https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tracert | hops, asterisks, /d |
| https://learn.microsoft.com/en-us/training/modules/plan-optimize-network-performance-for-teams-phone-system/2-understand-teams-network-requirements | client to Microsoft edge: RTT <100 ms, jitter <30 ms, loss <1% |
| https://www.rfc-editor.org/rfc/rfc8290.html | FQ-CoDel fights bufferbloat (opened via its info page) |
| https://www.cs.columbia.edu/~andreaf/new/documents/other/T-REC-G.114-200305.pdf | 150 ms, 400 ms planning limit, fibre 5 us/km, satellite 260 ms |

## Corrections found by opening sources
- The ITU index page cited before did not contain the 150 ms figure; replaced with the text of the standard.
- 400 ms was described as "too much"; it is a network planning limit.

## General guidance (no single source)
Offline checklist, symptoms by activity, traceroute interpretation, Mac and Linux commands, TTL meaning.

## Not tested
No real network run.
