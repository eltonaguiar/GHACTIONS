# Badge batch 143 - daily-scrutiny-engine

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52474834590](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52474834590) (latest completed success from this workflow's OWN runs endpoint, branch main, created 2026-12-29T07:40:56Z = 2026-12-29 02:40:56 EST)
- **Reviewed:** 2026-12-30T06:48:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint (`actions/workflows/289799539/runs?branch=main`); log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52474834590/logs`; every quoted line below asserted programmatically as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Runs `tools/per_class_scrutiny_engine.py --min-n 20`, which resolves per-class win rates from the audit DB and writes `reports/per_class_scrutiny_<date>.json`; also runs `tools/auto_shutdown_monitor.py` and `tools/check_one_sided_resolution.py`. The report is committed and pushed back to main.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-29T07:44:47.2220676Z Report saved to: reports/per_class_scrutiny_20261229.json
2026-12-29T07:44:49.2726723Z [main ebe779ac] chore(audit): daily scrutiny engine report [skip ci]
2026-12-29T07:44:56.0470569Z Pushed successfully on attempt 1
2026-12-29T07:44:48.9537268Z FAIL: 30 strategies with >= 20 resolved rows are 100% one-sided (FINDING#12):
2026-12-29T07:44:48.1545968Z ValueError: unsupported format character ''' (0x27) at index 246
```

## Caveat

Two swallowed failures under a green badge. (1) `auto_shutdown_monitor.py` crashed with `ValueError: unsupported format character ''' (0x27) at index 246` raised from pymysql `cursors.py` `return query % args` - a `%`-format bug in a SQL string - and the step line is `python3 tools/auto_shutdown_monitor.py ... || true`, so the HARD_STOP monitor never produced output and nothing failed. (2) `check_one_sided_resolution.py` returned FAIL (`FAIL: 30 strategies ... 100% one-sided`) but the step only turns that into a `::warning::`. The main scrutiny engine did complete: report written, commit `ebe779ac`, push attempt 1.

## What the next run must show

The same report/commit/push lines, plus either a fixed `auto_shutdown_monitor.py` (no ValueError traceback) or the `|| true` replaced by a gated step. The one-sided FINDING#12 count is a data finding, not a workflow failure, and should be tracked separately.
