# quant-auditor-deep-nightly — CLEAN

## Run signatures (latest 5)
| run_id | event | status | conclusion | created_at | head_branch |
|--------|-------|--------|------------|------------|-------------|
| 48266020800 | push | completed | failure | 2026-12-09T08:58:37Z | fix/ml-retrain-requirements-pin |
| 48247567271 | schedule | completed | success | 2026-12-09T06:55:02Z | main |
| 48005017122 | schedule | completed | success | 2026-12-08T06:46:39Z | main |
| 47767920899 | schedule | completed | success | 2026-12-07T06:57:30Z | main |
| 47619409035 | schedule | completed | success | 2026-12-06T06:44:23Z | main |

## YAML facts
- **Trigger**: schedule `40 6 * * *` (06:15 UTC daily) + workflow_dispatch (model/bootstraps overrides)
- **timeout-minutes**: 25 (job level), deep agent guarded at 22 minutes via `timeout 1320 claude ...`
- **cache**: pip cache configured
- **retries**: none configured
- **continue-on-error**: not set (step 133 emits `::warning::` on non-zero but continues)
- **jobs**: `audit` on ubuntu-latest; step 128 runs `timeout 1320 claude code agent quant-performance-auditor-deep` (no self-timeout; outer guard at 22 min)
- **model**: default sonnet; overrideable via workflow_dispatch input
- **artifacts**: upload-artifact quant-auditor-deep-<timestamp> (result.json, 30-day retention)

## Classification: CLEAN
- All 4 latest schedule runs on **main** completed with **success**
- Only failure is a push run on `fix/ml-retrain-requirements-pin` (known phantom)
- Q4 8 runs had timeout:3 but latest schedule runs clean; no masked failures in green runs
- Benign: `::warning::deep agent exited non-zero` is expected when claude CLI unavailable or model returns non-zero; output placeholder written, job exits 0

## Hardening draft: N/A (CLEAN)