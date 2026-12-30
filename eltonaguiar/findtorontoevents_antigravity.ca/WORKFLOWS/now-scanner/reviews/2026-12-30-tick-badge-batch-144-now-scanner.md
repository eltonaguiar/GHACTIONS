# Badge batch 144 - now-scanner

- **Verdict:** GREEN_VERIFIED
- **Run:** [52701059875](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52701059875) (latest completed success from this workflow's OWN runs endpoint, branch main, event schedule, created 2026-12-30T07:13:09Z = 2026-12-30 02:13:09 EST)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (cron seat f1)
- **Method:** run id resolved from this workflow's OWN runs endpoint (`actions/workflows/<id>/runs?branch=main`); log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52701059875/logs`; every quoted line below asserted programmatically as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Rapid-fire crypto scanner: tracks TP/SL/time exits for existing picks, scans 50 pairs, inserts new signals into MySQL, then commits result files (guarded by the conflict-marker check) and pushes.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-30T07:16:51.0997255Z 2026-12-30 07:16:51,099 [INFO]   Scanned 50 pairs in 36.6s
2026-12-30T07:16:51.3377679Z 2026-12-30 07:16:51,337 [INFO] Inserted 1 picks to MySQL
2026-12-30T07:16:51.8780740Z 2026-12-30 07:16:51,877 [INFO]   SCAN COMPLETE — 1 signals found in 42.6s
2026-12-30T07:16:58.3815459Z Pushed successfully on attempt 1
```

## Caveat

Only 1 signal in 50 pairs, and two strategies were auto-killed in the same run for low win rate (`st_atr_vol_breakout` WR=3.5% after 2117 picks, `st_fear_greed_contrarian` WR=3.1% after 30722 picks) - that is the kill-switch working, not a failure, but it shows the scanner's edge is thin.

## What the next run must show

The same `SCAN COMPLETE` with `Inserted N picks to MySQL` and a successful push; a sustained 0-signal streak would be the signal to investigate.
