# auto-shutdown-monitor — CLEAN

## Run signatures (latest 5)
| run_id | event | status | conclusion | created_at | head_branch |
|--------|-------|--------|------------|------------|-------------|
| 48266567047 | push | completed | failure | 2026-12-09T09:01:54Z | fix/ml-retrain-requirements-pin |
| 48260310391 | schedule | completed | success | 2026-12-09T08:22:58Z | main |
| 48018400020 | schedule | completed | success | 2026-12-08T08:18:54Z | main |
| 47779622741 | schedule | completed | success | 2026-12-07T08:21:38Z | main |
| 47627079934 | schedule | completed | success | 2026-12-06T08:17:08Z | main |

## YAML facts
- **Trigger**: schedule `6 8 * * *` (08:00 UTC daily) + workflow_dispatch
- **concurrency**: group `${{ github.workflow }}-${{ github.ref }}`, cancel-in-progress: true
- **timeout-minutes**: 10 (job level)
- **cache**: none configured
- **retries**: none configured
- **continue-on-error**: not set
- **jobs**: `monitor` job runs `ubuntu-latest`, calls `tools/auto_shutdown_monitor.py`

## Classification: CLEAN
- All 4 latest schedule runs on **main** completed with **success**
- Only failure is a push run on `fix/ml-retrain-requirements-pin` (known 0-job phantom, 1-line note)
- Q4 8 runs had timeout:2 but latest schedule runs are clean; no masked failures in green runs
- Benign: push failure on fix branch is expected phantom; real timeout issues appear resolved

## Hardening draft: N/A (CLEAN)