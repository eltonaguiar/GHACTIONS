# Run tracking: eltonaguiar/findtorontoevents_antigravity.ca

Measured 2026-12-21T22:54Z (UTC) by omp + agy swarms. Read-only: nothing cancelled or re-run.

## Denominator

- API: 447 workflow entries = 397 active + 50 disabled_manually
- Files on main: 436 (by filename: 18 API entries without a file, 7 files without an entry;
  the 4 `dynamic/` entries have no file by design)

## Last 1500 runs (pages 1-15)

874 success - 427 cancelled - 150 pending - 33 failure - 16 skipped
- Failure rate 2.2% raw; 3.6% with no-verdict runs (cancelled/skipped/pending) removed
- Cancellation churn outweighs real failures about 13:1
- Oldest queued/pending at audit: 50847207924 "Cross-System Signal Aggregator" (since 16:32Z)

## Trading-relevant inventory

253 distinct workflows appear in the 1500 runs; 119 are trading-relevant by name.
Latest run per workflow: 82 success, 32 pending, 4 failure, 1 skipped.
Failing trading workflows:

| workflow | latest failing run | root cause | action |
|---|---|---|---|
| Goldmine Tracker - Archive & Maintain | 50871033483 | `timeout or blocked` from findtorontoevents.ca during that run; endpoint answers 200 <0.4s now and the next runs were green | one-off, no change |
| Claude Gainer ML Live Scanner | 50891407320 | `scipy>=1.18.1` unresolvable on Python 3.11 (pandas 3.1.2 pin) | PR 2536: python-version 3.12 |
| [torontoevent.net] Spike Scanner | 50910411170 | GoDaddy WCAR bot-challenge on GitHub-hosted runner IPs; gx10 IP gets 200 JSON | PR 2537: runs-on gx10 (the only workflow moved to gx10) |
| DB Freshness Guardian | 50888827564 | 2 non-canonical `WON` rows; the heal path wrote classify_outcome() into status | PR 2538: canonical_status_for_pick() |
| Sports CLV Closing Capture | 50911773757 | `0 Pinnacle rows in the last 25h` (lowest priority per user) | open |

## Open PRs and their checks

| PR | change | checks at measurement |
|---|---|---|
| 2536 | Gainer ML Python 3.12 | 14 pass, 0 fail, 1 pending |
| 2537 | Spike Scanner -> gx10 | 15 pass, 0 fail |
| 2538 | resolver canonical status | 19 pass, 0 fail, 1 pending |

## Notes

- gx10 (192.168.2.52): 20 cores, load ~5, 3 runners, disk 81%. Keep only the WAF-blocked job there.
- This file is a dated record. INDEX.md is generated from WORKFLOWS/*/meta.json and is deliberately not hand-edited.
