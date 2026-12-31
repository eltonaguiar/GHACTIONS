# ml-staleness-watchdog — PROVISIONAL_GREEN

**Run:** 52761609158 (schedule, 8c8ef992, 2026-12-30T13:38:50Z, conclusion `success`)
**Evidence:** whole-run log zip, ANSI-stripped, 341 lines (one job: `check-freshness`)
**Verdict:** PROVISIONAL_GREEN held — the check ran with real results, but it is invoked `--warn-only`, so a stale or missing model can never make the run red.
**Cause:** the executed command is `python tools/assert_model_freshness.py --threshold-days 7 --warn-only`; it measured `9 fresh, 1 stale, 2 missing`. `claude_gainer_ml/models/training_meta.json` is 20.94 days old (3x the threshold), and two models are missing from disk. Artifact `ml-staleness-report` (644 B) was uploaded.
**Fix:** none yet. Removing `--warn-only` (or failing on `stale>0`) would turn the watchdog into a gate, but that is an owner decision because the estate would go red today.
**Re-verify:** the next run must show `stale=0 missing=0`, or the workflow must be changed to fail on them.

## Log evidence (verbatim)

```
python tools/assert_model_freshness.py \
ML Model Freshness Check (threshold 7.0d, now 2026-12-30T13:39:37.281970+00:00)
  [FAIL] claude_gainer_ml/models/training_meta.json                             age=20.94d   source=internal:trained_at
  [MISS] ml_gatekeeper/models/gatekeeper_model.joblib                           age=n/a      source=fs
Summary: 9 fresh, 1 stale, 2 missing, 0 skipped
fresh=9 stale=1 missing=2 skipped=0
```

## Side effects observed

- [x] artifact uploaded (`ml-staleness-report`, 644 bytes, id 18244613793)
- [ ] no gate: `--warn-only` means exit 0 regardless

## Next run must show

`fresh=11 stale=0 missing=0` (or a deliberate fail-on-stale change).
