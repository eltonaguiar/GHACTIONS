# ci-tests - PR #2455 review: holdout-power artifact freshness fix

**Verdict: MERGE-READY**  
The PR fixes the holdout-power artifact freshness failure (8 days old, limit 7) on main.

## Run under review (control/main-side defect)

- run id: `50051952394`  conclusion: `failure`  branch: `main`
- workflow file: `.github/workflows/ci-tests.yml`  
- failure: `tests/test_holdout_power.py::test_committed_holdout_power_artifact_is_current`
- log evidence (timestamped):  
  `2026-12-17T13:31:40.8503625Z E AssertionError: artifact is 8 days old (limit 7); run python3 tools/holdout_power_report.py`

## PR head verification

- PR #2455: `fix/holdout-power-refresh-20261217` (head sha: 501811d4f243...)
- Diff: only `docs/review_2026-12-08/holdout_power_gate.json` timestamp (+1/-1), plus new `updates/2026-12-17-holdout-power-artifact-refresh.md`
- Local pytest on PR head: `tests/test_holdout_power.py` → **18 passed in 2.39s**
- Key assertion `age <= ROT_DAYS` now passes (artifact generated 2026-12-17T15:33:58Z → 0 days old)

## What the PR does

1. Regenerates `docs/review_2026-12-08/holdout_power_gate.json` via `tools/holdout_power_report.py`  
2. Only the `generated_utc` timestamp changed; gate verdicts (C1 FAIL, C2 FAIL, C3 UNDERPOWERED, sizing=False) are preserved

## Why the UNSTABLE merge state

- PR #2455 touches only `docs/` and `updates/` paths
- `ci-tests.yml` uses path filters that exclude docs changes → CI Tests does NOT run on PR
- Running checks (gitleaks-tree, consistency-guards, conflict-marker-scan) are green
- The only "queued" check (guard) is unrelated (path-filtered)  
- **Main-side control**: ci-tests on main is RED (runs 50051952394, 50009433908 fail on holdout freshness)

## Recommendation

**MERGE** — this PR fixes the live defect on main (artifact freshness).  
After merge, the next scheduled run of ci-tests will verify the fix (artifact timestamp now passes the 7-day limit).

## Provenance

- Local verification: pytest on PR head 501811d4f243  
- Main defect evidence: run 50051952394 log line (above)  
- Diff read: gh pr diff #2455