# Review stub — bt-backtest-trades-sync-2.yml (UNVERIFIED)

**State:** NO FILE / NOT REGISTERED / 0 runs confirmed.

## Evidence (2026-12-09)
- `gh api .../actions/workflows/bt-backtest-trades-sync-2.yml` → **404 Not Found**.
- `gh api .../actions/workflows/bt-backtest-trades-sync-2.yml/runs?per_page=1` → **404 Not Found**.
- Local: **no** `bt-backtest-trades-sync-2.yml` in `.github/workflows/` (only `bt-backtest-trades-sync.yml` and `bt-backtest-trades-sync.yml.draft`).

## YAML facts
- None available — no file under this name locally or registered live. (The unsuffixed `bt-backtest-trades-sync.yml` is a separate workflow, already reviewed as SUSPECT.)

## Why 0 runs
Never registered under the `-2` name: file absent locally and no GitHub workflow id/runs endpoint. Most likely a planned/renamed variant that never landed, or was removed before ever being pushed as `.yml`.

## Disposition: DELETE from inventory
Stale sweep entry — nothing exists to disable and nothing to keep-manual. Drop `bt-backtest-trades-sync-2.yml` from the roster; track only `bt-backtest-trades-sync.yml`.
