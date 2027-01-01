# Verify ab_analysis - 2027-01-01 (badge backlog, batch 21)

- Run: 52907842340 (newest run of this workflow, schedule, main)
- Verdict: **SILENT_FAILURE**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
2026-12-31T05:22:48.6677359Z DB connect failed: (1045, "Access denied for user 'ejaguiar1_stocks'@'172.210.135.145' (using password: YES)")
2026-12-31T05:22:48.6768074Z zero_pnl_detector non-fatal
2026-12-31T05:23:24.4251819Z DB connect failed: (1045, "Access denied for user 'ejaguiar1_stocks'@'172.210.135.145' (using password: YES)")
2026-12-31T05:23:24.4354712Z cot_step7_friction non-fatal
2026-12-31T05:23:25.6951421Z [main da309517] chore: A/B analysis + zero-PnL audit refresh [skip ci]
2026-12-31T05:23:25.6952320Z  17 files changed, 490 insertions(+), 476 deletions(-)
2026-12-31T05:23:40.0722413Z Pushed successfully on attempt 2
2026-12-31T05:23:40.1091983Z   "generated_at": "2026-12-30T05:22:17.023814+00:00",
2026-12-31T05:23:40.1250834Z     "verdict": "FAIL",
```

## Mechanism

The run is green and did land a real commit ([main da309517], 17 files changed, pushed on attempt 2), but two producer steps failed on MySQL access-denied and were masked by `|| echo ... non-fatal`: zero_pnl_detector and cot_step7_friction_adjusted_mc both logged a 1045 connect failure and were still reported as `success` in the workflow's own step-outcome table (O_ZERO_PNL/O_DSR=success). The CT=F DSR gate therefore republished yesterday's file (generated_at 2026-12-30T05:22:17Z, verdict FAIL) and the summary downgraded it to ATTENTION instead of a failure.

## Caveat

Masked DB failure on two legs (#1917 class); A/B analysis itself reports no A/B-tagged picks yet.

## Next run must show

A DB-backed producer line that is not a 1045 (rows read, or a fresh generated_at in cot_step7_friction_adjusted_mc.json), or a red step - never `non-fatal` after a failed connect.

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
