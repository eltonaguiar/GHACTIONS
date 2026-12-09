# Review stub — torontoevent-backtest-and-deploy-roocode.yml (UNVERIFIED)

**State:** DELETED live (under uppercase `ROOCODE` name) — sweep's "0 runs" is wrong for total history.

## Evidence (2026-12-09)
- Lowercase-as-listed `.../torontoevent-backtest-and-deploy-roocode.yml` → **404** (GitHub paths are case-sensitive).
- Exact-case `.../torontoevent-backtest-and-deploy-ROOCODE.yml` → state **`deleted`**, name "[torontoevent.net] Run Backtests & Deploy Dashboards (ROOCODE)", id 281983609.
- Exact-case runs → **total_count = 3087** (not 0). Sweep 0 = deleted workflows drop out of current listings/window.
- Local: `torontoevent-backtest-and-deploy-ROOCODE.yml.disabled` present; successor-named `torontoevent-backtest-and-deploy.yml` also present.

## YAML facts (from .disabled file)
- `on`: schedules `0 6 * * *`, `*/15 14-21 * * 1-5`, `0 */4 * * 0,6` + push to `main` on KIMI_* strategy/dashboard paths (incl. the workflow file itself, uppercase) + `workflow_dispatch`.
- Job `backtest-ROOCODE`: contents:write; no job timeout shown in head.

## Why 0 runs in sweep
File deleted/disabled upstream (only `.yml.disabled` remains locally) → GitHub state `deleted`, no new runs, absent from sweep listing.

## Disposition: DELETE (already deleted live)
Keep the `.disabled` tombstone if desired; do not re-enable the ROOCODE variant — the non-ROOCODE `torontoevent-backtest-and-deploy.yml` is the live successor line.
