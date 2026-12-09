# Review stub — battle_test.yml (UNVERIFIED)

**State:** DELETED live — sweep's "0 runs" is wrong for total history (see discrepancy below).

## Evidence (2026-12-09)
- `gh api .../actions/workflows/battle_test.yml` → state **`deleted`**, name "Real-Time Battle Test - Eliminate Losers, Optimize Winners", id 281983778.
- `gh api .../actions/workflows/battle_test.yml/runs?per_page=1` → **total_count = 371** (not 0).
- Discrepancy: 0 in sweep = 0 in the sweep window / absent from current workflow listing because state is `deleted`; historically it ran 371 times. File still present in the local gha-review snapshot, absent/deleted on the live default branch.

## YAML facts (local snapshot `.github/workflows/battle_test.yml`)
- `on`: schedule `44 * * * *` (hourly) + push to `main` on `battle_test_real_time.py`/workflow paths + `workflow_dispatch`.
- Job `battle-test`: `timeout-minutes: 45`, contents:write + actions:read, concurrency `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false`.

## Why 0 runs in sweep
Workflow file deleted upstream → GitHub marks it `deleted` and it drops out of listings/sweeps; no new runs are produced.

## Disposition: DELETE (already deleted live)
Nothing to disable or keep-manual. Ensure the file stays removed (or `.disabled`) on main; do not resurrect without a fresh review — it was an hourly writer.
