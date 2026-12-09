# Review stub - gha-quality-framework.yml (SUSPECT)

**State:** RECOVERED - latest schedule run green, but this workflow has a HIGH historical failure rate (68.75%) driven by `timeout` (61) and `failed_step` (6). Root cause is the historical bare `git push` being replaced by `safe_push.sh`; current YAML reflects the fix.

## Trigger / schedule
- `on`: `workflow_dispatch` + schedule cron `'13 */6 * * *'` (every 6h).

## YAML facts
- Concurrency: `group: gha-quality-framework`, `cancel-in-progress: false` (self-pushes a report commit; serialize).
- `timeout-minutes: 15`.
- Permissions: `contents: write`.
- Checkout with `persist-credentials: true`; setup-python 3.12; pip install pyyaml.
- Steps: compile+self-test the framework, gate on new blocking violations vs baseline, write the report (`always()`), commit report via `safe_push.sh` (the YAML comment explicitly notes the old bare `git push` was unbounded and killed the job as `cancelled` at the 15-min cap).

## Cost / reliability (ledger)
- 52 runs, 56 total min, ~1.1 min avg; `fail_pct: 68.75`. Historical `timeout:61`, `failed_step:6`. Two failing schedule runs captured in the failure cache: `48129000161` and `48059056856` (both 2026-12-08).

## Evidence - current status
- Latest schedule run `48197520661` `success` 2026-12-09T00:36:23Z.
- Cached triage shows `failed_step` at **"Gate on NEW blocking violations (baseline)"** (runs 46825825994, 45921369405) - `step_failed_no_diagnostic`. That step exits non-zero when NEW blocking quality violations are found vs baseline, so a red there is a *deliberate gate firing* (a quality regression in the fleet), not an infra failure.

## Root cause / disposition
- `timeout:61`: the pre-`safe_push.sh` bare `git push` hung until the 15-min cap cancelled the job with the report commit made but never pushed (the file's own comment documents this exact mode). Now routed through `safe_push.sh`, so the timeout class is fixed.
- `failed_step:6`: the baseline gate firing on new blocking violations - by design. This is a real signal, not a defect.
- **Disposition: KEEP.** Green now. The 68.75% historical fail is mostly the fixed push-timeout class plus intentional gate firings. Review any *new* red where the baseline gate fires to confirm it is a genuine fleet regression and not a false-positive rule.
