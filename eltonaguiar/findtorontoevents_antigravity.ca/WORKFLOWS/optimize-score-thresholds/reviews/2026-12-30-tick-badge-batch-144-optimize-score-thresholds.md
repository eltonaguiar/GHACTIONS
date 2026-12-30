# Badge batch 144 - optimize-score-thresholds

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52669358076](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52669358076) (latest completed success from this workflow's OWN runs endpoint, branch main, event schedule, created 2026-12-30T03:14:56Z = 2026-12-29 22:14:56 EST)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (cron seat f1)
- **Method:** run id resolved from this workflow's OWN runs endpoint (`actions/workflows/<id>/runs?branch=main`); log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52669358076/logs`; every quoted line below asserted programmatically as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Pulls the live dashboard payload (3500 closed picks), runs score calibration + walk-forward, computes per-asset-class dynamic thresholds, writes `context_rankings.json`, `walkforward_results.json` and `score_thresholds.json`, commits and pushes them.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-30T03:15:42.5793164Z Dashboard data found: 3500 closed picks
2026-12-30T03:15:42.9331887Z Loaded 3500 closed picks from audit_dashboard/data/dashboard_data.json
2026-12-30T03:15:42.9334307Z === GLOBAL: 3500 picks, WR=44.8%, PF=1.12, Exp=0.186, Action=neutral ===
2026-12-30T03:15:43.6435436Z           BOND: threshold=50, PF=0.00, WR=0.0%, n=0
2026-12-30T03:15:43.6439388Z            ALL: threshold=65, PF=36.73, WR=88.2%, n=16
2026-12-30T03:15:43.6444849Z Wrote thresholds to data/score_thresholds.json
2026-12-30T03:15:44.9239783Z [main 6c7d7e2b] auto: update context rankings and score thresholds [skip ci]
2026-12-30T03:15:55.2790673Z Pushed successfully on attempt 1
```

## Caveat

Thresholds are published even when the sample is empty or tiny: `BOND`/`FUTURES` get threshold=50 from n=0 (`PF=0.00`), and the `ALL`/`CRYPTO` thresholds sit at PF~36 on n=15-16 - the PF is an artefact of a handful of trades, so those thresholds are effectively unfitted. Downstream consumers cannot tell a measured threshold from a default.

## What the next run must show

A per-class `n=` next to each published threshold (or a minimum-n guard that leaves the previous value in place), and the same commit/push success.
