# The ML halt was reading a 197-day-old report — and a field name it does not write

**Measured 2026-12-10T17:43:48Z**, following the halt artefact from run `48593673333`.

## Root cause, one level down

`alpha_engine/ml_health_monitor.py` does not measure the pipeline. It reads
`alpha_engine/data/feature_health_report.json` and publishes what it finds. That file says:

```json
"generated_at": "2026-05-27T06:11:32.923861+00:00",
"total_features": 32, "alive_features": 2, "dead_features": 30,
"health_score": 0.0625, "total_picks_analyzed": 5, "picks_with_features": 5
```

**197 days old, computed from 5 picks.** The monitor republished it on 2026-12-10T17:07:35Z as `action: "halt"` with no
indication that the input was from May.

## And a field name that never matched

The report writes **`alive_features`**. The monitor read:

```python
features_online = int(report.get("features_online", report.get("active_features", 0)) or 0)
```

Neither key exists, so `features_online` was **0 regardless of content** — the report said 2 alive and the monitor published 0,
and `coverage_pct = 0/32 = 0.0`. The published `0.0%` coverage was an artifact of a wrong key, not a measurement.

## Shipped: PR #2091

- read `alive_features` in the fallback chain
- report `report_generated_at`, `report_age_days`, `report_stale`
- when the report is older than `MAX_REPORT_AGE_DAYS = 7`, fail closed **with the age in the reason**:
  `feature_health_report.json is 197 days old (> 7d): health_score=0.06 describes an old picks sample, not the current pipeline`

**Tests:** `tests/test_ml_health_report_staleness.py`, 6 cases, stdlib only. Measured both ways — **`6/6 OK`** on the branch and
**`FAILED (failures=2, errors=3)`** against unpatched `main`, including `AssertionError: 0 != 30` and `KeyError: 'report_stale'`.

## What is still open

The ML ranker still scores nothing: the champion `rf_model.pkl` scaler expects **8** features, the runtime builds **37**, and
`FEATURES` declares **39**. Fixing that is a retrain-or-subset decision on the live scoring path — not shipped, and stated as
not shipped.

And the reason nobody noticed the May report: `generate_health_report()` is called from `forward_validator.py`,
`improvement_cycle.py`, `hourly_performance_monitor.py`, `backfill_ml_features.py` and `kill_switch.py` — but the artefact on
disk has not moved since May, so whatever path used to run it is not running. That is the next thing to chase, and a monitor that
now refuses to publish a stale report as current is what will make it visible.

## Rule

**A monitor that reads one file cannot tell you the pipeline is halted — only that the file says so.** Publish the input's age
next to its verdict, or the verdict is about 197 days ago.
