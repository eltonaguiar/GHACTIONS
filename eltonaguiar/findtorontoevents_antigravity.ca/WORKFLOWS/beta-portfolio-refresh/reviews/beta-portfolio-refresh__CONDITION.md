# beta-portfolio-refresh — CONDITION (corrected)

**Final classification: CONDITION** (unchanged; prior C7 = CLEAN, retained as prior claim)

## Run signature
- Prior stub (unverified this pass): latest schedule main 46591557410 success 2026-12-01T06:34:56Z; prior 41281067407 success 2026-11-01.
- This pass: GitHub 403 rate-limit 10:22Z (reset 10:44Z) — **runs unverified**. Monthly cadence: next run 2027-01-01.

## Corrected YAML facts (97 lines) — prior stub confirmed
- Cron `"10 6 1 * *"` (1st monthly 06:10 UTC; inline comment says 06:20 — comment/code drift, code wins) + `workflow_dispatch: {}`; concurrency group `beta-portfolio-refresh`, `cancel-in-progress: false`; permissions `contents: write`; timeout 30 min; no cache, no artifact upload
- Single `continue-on-error: true` on ETF price-refresh step (L48), explicitly intentional (L41–47 comment re `lint_workflow_masking.py`): step captures rc + refreshed-ticker count and emits `::warning ...title=ETF price refresh masked::` when rc≠0 or refreshed=0 (L84–86), then `exit 0`
- Recompute + commit steps have no coe; commit via `safe_push.sh` (L97); `git add ... || true` staging only (L94)

## Evidence
- CSV: Q4, 1 run, 1.0 min, 0.0% failure, `GREEN_VERIFIED`, coe=3 per CSV counter (1 real step + comment mentions), cache_pip False.
- Prior C7 CLEAN rationale verified in YAML (annotated masking). Remaining watch item, unverified: weights recomputed from stale prices still commit green after a masked outage — warning is the only signal.

## Draft fix
- None required. Optional: `upload-artifact@v6, if: always()` for `beta_portfolio_status.json`; optional zero-row assert in recompute step (weights file non-empty + `etf_daily_ohlcv` max trade_date within N days, else `::warning` escalated in summary).
