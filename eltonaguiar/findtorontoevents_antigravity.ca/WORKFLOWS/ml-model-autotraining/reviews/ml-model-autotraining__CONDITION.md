# Review stub — ml-model-autotraining.yml (CONDITION)

- **Repo / path:** `eltonaguiar/findtorontoevents_antigravity.ca` / `.github/workflows/ml-model-autotraining.yml`
- **Flagged:** CONDITION — schedule Q4 32 runs, 156 min, signature `timeout:6`
- **Reviewed:** 2026-12-09

## Run evidence (main, schedule only)
| Run # | Run ID | Created (UTC) | Event | Conclusion |
|---|---|---|---|---|
| 802 | 48247214910 | 2026-12-09 06:52 | schedule | success |
| 801 | 48199507376 | 2026-12-09 00:49 | schedule | success |
| 800 | 48132578190 | 2026-12-08 18:38 | schedule | success |
| 799 | 48062161362 | 2026-12-08 12:41 | schedule | success |
| 798 | 48004734182 | 2026-12-08 06:44 | schedule | success |

- Last 100 schedule runs on `main`: **100 success / 0 failure / 0 timed_out**.
- Latest log (48247214910, first matching lines): `Needs training: False` → `Training not needed. Skipping.` — no `No space` / timeout errors. Caveat: green streak is dominated by the no-op path; training-path timing is not exercised every run.
- Ignored phantom: run 803 (48266221111) push/failure on `fix/ml-retrain-requirements-pin` = known 0-job phantom.

## YAML facts
- `on.schedule`: `35 */6 * * *` (every 6h) + `workflow_dispatch` (force_retrain/model_type inputs)
- Concurrency: workflow/ref, `cancel-in-progress: false`
- Job `check-and-train`: `timeout-minutes: 45`, `ubuntu-latest`, `fetch-depth: 0, filter: blob:none`
- `permissions: contents: write, actions: read`
- Disk mitigation in place (lines 49–58): frees dotnet/android/ghc/CodeQL + `docker system prune` before heavy ML install — comment cites prior `No space left on device` failures (fix per run #24565146388)
- Cache: `setup-python cache: pip`; installs use `pip install --no-cache-dir pandas numpy scikit-learn xgboost lightgbm …` (unpinned)
- `continue-on-error: true` on SHAP install/generate/upload steps only; consensus training `sys.exit(1)` on failure; quality training catches exception (non-fatal)
- Push: 3-attempt `safe_push.sh` retry loop in commit step; downloads `forward-tracking-db` artifact from latest successful `forward-tracking-v2.yml` run

## Classification: **RECOVERED**
Historical `timeout:6` does not reproduce: 100/100 recent schedule runs on main succeed, and the documented root cause (disk exhaustion from xgboost/nccl/scipy install) has an in-place mitigation (disk-free step + `--no-cache-dir` + pip cache). Residual caveat: most green runs skip training (`needs_training=false`), so the heavy training path itself is only intermittently proven exercised.

## Recommended hardening
- None required now; monitor next `needs_training=true` run's duration vs 45-min timeout.
- Optional: defer heavy ML pip install until after the training gate (currently installed unconditionally before the check) to cut no-op-run cost/risk.
