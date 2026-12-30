# Badge batch 141 - mercury2-scan

- **Verdict:** GREEN_VERIFIED
- **Run:** [52681633652](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52681633652) (latest completed run from this workflow's OWN runs endpoint: conclusion success, schedule, branch main, created 2026-12-30T04:47:23Z)
- **Reviewed:** 2026-12-30T05:55:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log zip pulled with `gh api .../actions/runs/52681633652/logs`; every quoted line asserted as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Hourly Mercury-2 crypto scanner: scores the symbol universe, updates the pick book, writes quality metrics and commits results to main.

## Cited runtime evidence (verbatim)

```log
[funding] BTCUSDT: all endpoints failed
funding_z=0.00
Active: 6 | Closed: 643 | New: 0
Stats: WR_econ=39.5% WR_tp_hit=36.1% P&L=213.90%
[INFO] Mercury2: 0/6 picks pushed to audit trail
Pushed successfully on attempt 1
```

## Caveat

Two degraded legs under a green badge: (1) the funding-rate fetch failed for EVERY symbol (118 `all endpoints failed` lines), so every `funding_z` is 0.00 - the funding feature contributes nothing; (2) the audit-trail push wrote 0/6 picks (`MySQL record_raw_pick wrote no rows ... removing the SQLite row`). The second is NOT proven a defect: at_raw_picks is written with INSERT IGNORE, so 0 rows is consistent with duplicate dedup hashes on already-recorded active picks. The quality step also self-reports `low_linear_ic` (pearson 0.0232).

## What the next run must show

A run where funding endpoints answer (non-zero funding_z) and where the audit-trail push either records new picks or the 0-row path is explained as duplicate rather than counted as failure.
