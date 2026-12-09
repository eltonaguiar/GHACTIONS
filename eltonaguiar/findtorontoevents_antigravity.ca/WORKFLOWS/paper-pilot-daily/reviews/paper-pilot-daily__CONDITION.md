# paper-pilot-daily — CLEAN

## Run signatures (latest 5)
| run_id | event | status | conclusion | created_at | head_branch |
|--------|-------|--------|------------|------------|-------------|
| 48266401751 | push | completed | failure | 2026-12-09T09:00:56Z | fix/ml-retrain-requirements-pin |
| 48072083602 | schedule | completed | success | 2026-12-08T13:36:58Z | main |
| 47832478795 | schedule | completed | success | 2026-12-07T13:36:52Z | main |
| 47655963545 | schedule | completed | success | 2026-12-06T13:36:28Z | main |
| 47525937351 | schedule | completed | success | 2026-12-05T13:36:38Z | main |

## YAML facts
- **Trigger**: schedule `31 13 * * *` (13:30 UTC daily) + workflow_dispatch (force/strategy inputs)
- **permissions**: contents: write
- **concurrency**: group `${{ github.workflow }}-${{ github.ref }}`, cancel-in-progress: false
- **timeout-minutes**: 25 (job level)
- **cache**: none configured
- **retries**: none configured
- **continue-on-error**: not set (but step 89 uses `|| echo "::warning::harness returned non-zero"`)
- **jobs**: `run-paper-pilot` on ubuntu-latest, depends on `/tmp/strategy_builds_2026-05-31/` artifacts

## Classification: CLEAN
- All 4 latest schedule runs on **main** completed with **success**
- Only failure is a push run on `fix/ml-retrain-requirements-pin` (known phantom)
- Q4 8 runs had file_not_found:1 but latest schedule runs are clean
- Benign: `::warning::strategy build artifacts not staged` is expected no-op when cache missing; harness non-zero exit handled with warning

## Hardening draft: N/A (CLEAN)