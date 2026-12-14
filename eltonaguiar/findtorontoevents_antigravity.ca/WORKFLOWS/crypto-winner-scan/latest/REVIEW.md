# crypto-winner-scan — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 49186699231 (schedule, attempt 1, 2026-12-14T00:41:38Z, Crypto Winner Scanner  Auto Scan)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T04:01Z

## Cited log lines

```
2026-12-14T00:41:47.1109429Z Pairs scanned: 109
2026-12-14T00:41:47.1110799Z Winners found: 0
2026-12-14T00:41:47.5166247Z Total signals: 611
```

## What this establishes

Live scan + resolve + stats calls all returned structured results, and the leaderboard printed totals that match the endpoint.

## Caveat

No new winners today; the 611-signal ledger is being tracked normally.

## Method

Run id resolved from this workflow's own `/actions/workflows/crypto-winner-scan.yml/runs?branch=main&per_page=5` endpoint (never borrowed from a neighbouring workflow); the newest scheduled run is reviewed. Every cited line above was re-checked programmatically as an exact substring of that run's own log after ANSI stripping. Executor echoes (`[command]`, shell `echo`, `print(` source, YAML bodies) were excluded before framing.
