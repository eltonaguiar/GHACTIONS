# growth-stock-screener-daily — CONDITION (corrected)

**Final classification: CONDITION** (was HARDEN in prior F3 stub — changed, marker claim retracted)

## Retraction
Prior F3 stub claimed merge-conflict markers in concurrency/checkout blocks. **FALSE on main snapshot**: targeted `Select-String` for the literal marker pattern 2026-12-09 = 0 hits in this file. The concurrency comment at lines 22–24 is ordinary YAML comment text, not a conflict.

## Corrected YAML facts (110 lines)
- Name: `Growth Stock Screener Daily`; cron `'28 14 * * 1-5'` + `workflow_dispatch: {}`
- Concurrency: group `growth-stock-screener-${{ github.event_name == 'push' && 'push' || 'cron' }}` (dead `push` branch — no push trigger), `cancel-in-progress: false` pinned literal (comment lines 22–24 explains)
- Permissions: `contents: write`; timeout 25 min, `ubuntu-latest`; checkout@v6 fetch-depth 0, setup-python@v6 (no pip cache)
- `continue-on-error: true` ×3: screener step (L55), upload-artifact step (L63), commit+push step (L73)
- Install masking: `pip install -r requirements.txt || true` (L50)
- Commit step: missing picks file → echo + `exit 0` (L75–78); uses `safe_commit_push.sh` if present else inline pull-rebase/push
- Step summary reports `screener_outcome` and `total_picks` (0 if file missing) — failure visible in summary, job still green

## Evidence
- CSV: Q4, 6 runs, 0.0% failure, avg 3.3 min, `GREEN_VERIFIED`, coe=3, cache_pip False.
- GitHub runs **unverified this pass** (403 rate-limit probe 10:22Z, reset 10:44Z; stopped).
- Real defect is masking, not markers: screener crash = coe + summary line only; missing-output commits skip silently green.

## Draft fix
1. Drop `continue-on-error` from the screener step (or add a gate step: `if: steps.run_screener.outcome != 'success'` → `::error` + exit 1).
2. Remove `|| true` from `pip install -r requirements.txt`.
3. Zero-row assert: fail when `growth_stock_picks.json` missing or `total_picks == 0` on a scheduled run (replace L75–78 silent `exit 0`).
4. Pin concurrency group to literal `growth-stock-screener-cron`.
