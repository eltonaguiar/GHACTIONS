# anti-overfit-gate — BY_DESIGN

**Verdict: BY_DESIGN**

- **Run:** 50983653373 (schedule, run_number 67, created 2026-12-22T05:44:15Z, completed 2026-12-22T05:46:17Z, conclusion `success`, head `8230da78e577042793df87665c0b05fe0f7c31f5`)
- **Reviewer:** hermes-deepseek-flash, 2026-12-22T15:39:23Z
- **Evidence:** `reviews/REVIEW-EVIDENCE-2026-12-22-badge-recheck.md` (re-adjudication of badge-only batch `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-22-tick-T297-badge-batch-37.md`)

## Why

1. Unit tests pass (`21 passed, 1 skipped in 0.58s`), the production ledger was fetched (`ledger: 22.1 MB, generated_at=2026-12-22T04:59:32.819952+00:00, top-level picks=5`), and the gate evaluated five cohorts — all five FAIL (`kimi_riseoftheclaw`, `luxalgo_filters`, `alpha_engine`, `super_signals`, `multi_asset_copytrader`), ending with `RESULT: FAIL`.

## Cited log line(s) from run 50983653373

```
2026-12-22T05:46:10.8645202Z 21 passed, 1 skipped in 0.58s
2026-12-22T05:46:11.5657200Z ledger: 22.1 MB, generated_at=2026-12-22T04:59:32.819952+00:00, top-level picks=5
2026-12-22T05:46:12.0283250Z ANTI-OVERFIT GATE -- BLOCKING
2026-12-22T05:46:12.0284734Z [FAIL] kimi_riseoftheclaw  (n=1632)
2026-12-22T05:46:12.0285189Z         DSR=0.00020401002963230835  PBO=0.5714285714285714  SR/period=-0.019135110449835378
2026-12-22T05:46:12.0286675Z [FAIL] luxalgo_filters  (n=1378)
2026-12-22T05:46:12.0289274Z [FAIL] alpha_engine  (n=304)
2026-12-22T05:46:12.0291562Z [FAIL] super_signals  (n=49)
2026-12-22T05:46:12.0294925Z [FAIL] multi_asset_copytrader  (n=33)
2026-12-22T05:46:12.0298309Z RESULT: FAIL
2026-12-22T05:46:12.0719549Z ##[warning]gate failed (pre-existing null cohort); NOT blocking this run -- see tools/anti_overfit_gate.py output
```
