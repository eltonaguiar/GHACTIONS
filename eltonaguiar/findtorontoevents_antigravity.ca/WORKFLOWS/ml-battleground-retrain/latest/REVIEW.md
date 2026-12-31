# ml-battleground-retrain - GREEN_VERIFIED

**Run:** 52916076379 (repository_dispatch, e2006afd, 2026-12-31T06:28:58Z, attempt 1, conclusion `success`)

**Evidence:** whole-run log zip, ANSI-stripped, 571 lines across 2 job-log files

**Verdict:** the retrain ran, wrote its summary and published the models to main: System B was retrained (no prior model on the runner checkout), System C was skipped for insufficient trades, and the commit reached main on push attempt 1.

**Cause:** System A and B had no model in the fresh checkout, so both were (re)trained; System C has only 5 closed trades (< 10) and is intentionally skipped.

**Fix:** none needed

**Re-verify:** System C starts training once it has 10 closed trades; confirm the pushed models are the ones the picker loads.

## Log evidence (verbatim)

```
2026-12-31T06:30:37.2098048Z 2026-12-31 06:30:37,197 [retrain_on_live] System C: only 5 closed trades (need 10). Skipping.
2026-12-31T06:30:37.2098879Z Retrain summary saved to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/ml_battleground/retrain_summary.json
2026-12-31T06:30:37.8318888Z [main cbddb539] ML Battleground retrain 2026-12-31T06:30:37Z [skip ci]
2026-12-31T06:30:46.3306038Z Pushed successfully on attempt 1
```

## Side effects observed

- [x] retrain summary written
- [x] models committed and pushed to main
- [x] push retry loop not exercised (attempt 1)

## Next run must show

Same summary lines with System C either trained (>=10 trades) or still explicitly skipped.
