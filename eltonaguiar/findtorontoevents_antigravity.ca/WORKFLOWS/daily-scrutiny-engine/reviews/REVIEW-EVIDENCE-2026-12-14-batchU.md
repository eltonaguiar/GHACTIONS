# daily-scrutiny-engine — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 49083170840 (schedule, attempt 1, created 2026-12-13T07:42:12Z, Daily Scrutiny Engine)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T05:10Z

## Cited log lines

```
2026-12-13T07:44:46.4625398Z Found 69 (source, class) pairs with n>=20
2026-12-13T07:44:46.4625928Z Report saved to: reports/per_class_scrutiny_20261213.json
2026-12-13T07:45:34.2778586Z Pushed successfully on attempt 1
```

## What this establishes

The engine executed against live data (69 source/class pairs at n>=20), wrote the dated report, and committed it to main (3243 insertions in `reports/per_class_scrutiny_20261213.json`).

## Caveat

Two findings print as failures but are wired warning-only by design: `FAIL: 31 strategies with >= 20 resolved rows are 100% one-sided (FINDING#12)` runs under `if ! python3 tools/check_one_sided_resolution.py ...; then echo "::warning::..."; fi`, and the sibling auto-shutdown monitor reported `Problems: 30` (30 HARD_STOP sources). So this green certifies the report is produced and published — it does not certify the strategies are healthy. 31 one-sided resolution sets remain an open data-quality finding.

## Method

Run id resolved from this workflow's own `/actions/workflows/daily-scrutiny-engine.yml/runs?branch=main&per_page=10` endpoint (never borrowed from a neighbouring workflow); the newest scheduled run is reviewed. Every cited line above was re-checked programmatically as an exact substring of that run's own log after ANSI stripping. Executor echoes (`[command]`, shell `echo`/`printf` source, `print(` source, YAML bodies) were excluded before framing — where a fact could not be established from a log line it is labelled as external evidence and sourced.
