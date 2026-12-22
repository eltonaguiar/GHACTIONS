# momentum-scanner — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 51013718221 (schedule, created 2026-12-22T08:43:39Z, completed 2026-12-22T08:46:12Z, conclusion success, head `a11bcb2628`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22T11:26:00Z

## Cited log lines

```
momentum-scan	UNKNOWN STEP	2026-12-22T08:45:21.5165938Z   Found 144 USDT pairs with >$1M volume
momentum-scan	UNKNOWN STEP	2026-12-22T08:45:21.5172291Z   Scanning 39 momentum symbols...
momentum-scan	UNKNOWN STEP	2026-12-22T08:45:21.5186457Z   TOTAL: 22 momentum picks from 39 new symbols
momentum-scan	UNKNOWN STEP	2026-12-22T08:45:21.5187193Z Saved to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/genome/data/momentum_scalp_picks.json
momentum-scan	UNKNOWN STEP	2026-12-22T08:45:42.4312583Z   TRACKED LIVE PICKS GENERATOR
momentum-scan	UNKNOWN STEP	2026-12-22T08:45:42.4326572Z   TOTAL: 15 picks from 5 strategies
momentum-scan	UNKNOWN STEP	2026-12-22T08:45:42.4327299Z Saved 15 picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/genome/data/tracked_live_picks.json
momentum-scan	UNKNOWN STEP	2026-12-22T08:46:02.3933585Z   Results: TP=0 SL=0 Expired=0 Pending=22
momentum-scan	UNKNOWN STEP	2026-12-22T08:46:02.3935570Z   Results: TP=0 SL=0 Expired=0 Pending=15
momentum-scan	UNKNOWN STEP	2026-12-22T08:46:02.8506152Z [main 5f5cc25e] Momentum scan + outcome check: 2026-12-22 08:46 UTC [skip ci]
momentum-scan	UNKNOWN STEP	2026-12-22T08:46:02.8506605Z  5 files changed, 708 insertions(+), 712 deletions(-)
momentum-scan	UNKNOWN STEP	2026-12-22T08:46:10.3508769Z    7c06563e7..25fb0fd84  HEAD -> main
momentum-scan	UNKNOWN STEP	2026-12-22T08:46:10.3511080Z Pushed successfully on attempt 1
```

## What this establishes

The scanner found 144 USDT pairs above $1M volume, scanned 39 new symbols, generated 22 momentum picks and 15 tracked live picks from 5 strategies, committed `5f5cc25e` and pushed `25fb0fd84` to main on attempt 1.
The files on main carry the same generated_at and counts (22 / 15 picks). The only warnings are 5 kline-fetch failures for the non-ASCII symbol 币安人生USDT. Full evidence in `reviews/REVIEW-EVIDENCE-2026-12-22-momentum-scanner.md`.
