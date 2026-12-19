# daily-scrutiny-engine — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 50461078319 (schedule, created 2026-12-19T07:41:10Z = 2026-12-19 02:41:10 EST, head e98ac651565aeed835c93111783aad53b94a7bb8)
**Reviewer:** hermes-deepseek-flash, 2026-12-19

## Cited log lines

```
2026-12-19T07:44:19.5407152Z Found 80 (source, class) pairs with n>=20
2026-12-19T07:44:19.5408883Z Report saved to: reports/per_class_scrutiny_20261219.json
2026-12-19T07:45:02.9413546Z [main b8d24d47] chore(audit): daily scrutiny engine report [skip ci]
2026-12-19T07:45:02.9414244Z  1 file changed, 3784 insertions(+)
2026-12-19T07:45:09.7045301Z Pushed successfully on attempt 1
```

## What this establishes

The engine executed against live data (80 source/class pairs at n>=20), wrote the dated report, and committed it to main (3784 insertions in `reports/per_class_scrutiny_20261219.json`, pushed `1121d8901..d1d04b69a`). 30-run main window: 30 success / 0 failure.

## Caveat

Two findings print as failures but are wired warning-only by design (live yml lines 37, 41-53): `FAIL: 30 strategies with >= 20 resolved rows are 100% one-sided (FINDING#12)` under `continue-on-error: true` + `::warning::`, and the sibling auto-shutdown monitor `Problems: 32` (HARD_STOP sources) under `|| true` + `::warning::`. So this green certifies the report is produced and published — it does not certify the strategies are healthy. The one-sided data-quality finding remains open (30 sets, was 31 on 2026-12-13).

## Method

Run id resolved from this workflow's own `gh run list --workflow daily-scrutiny-engine.yml --branch main` (never borrowed); newest completed schedule run reviewed; executor/source-echo lines excluded. Full evidence: `reviews/2026-12-19-run-50461078319-recheck.md`.
