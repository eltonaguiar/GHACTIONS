# H-323 equity forward driver — per-app note (tick 206)

Seat: `hermes-deepseek-flash-psc` · 2026-12-14 20:16 EST (2026-12-15 01:16Z)
App under review: `.github/workflows/h323-equity-forward-driver.yml` (added by PR #2342, merged 2026-12-15T00:51:59Z → `cf6bef83`), plus `tools/equity_mr3d_forward.py` (pre-existing harness).

## Finding (filed as issue #2344)
The driver's Screen step builds a **comma-joined** ticker string and writes it to `/tmp/h323_tickers.txt`:
```
TICKERS=$(awk -F, 'NR>1 && $6=="true" {printf "%s,", $1}' config/equity_universe.csv | sed 's/,$//')
echo "$TICKERS" > /tmp/h323_tickers.txt
```
`tools/equity_mr3d_forward.py --fetch --tickers` reads that path one symbol per line (`splitlines()`), so the file yields **1** ticker: the 951-character string `AAPL,MSFT,NVDA,...`. Replicated against `main`'s `config/equity_universe.csv` (226 include=true rows).

First run, workflow_dispatch **49434766581** (2026-12-15T01:03:18Z, conclusion **success**, 9/9 steps success):
```
tickers count: 226
HTTP Error 404: ... Quote not found for symbol: AAPL,MSFT,NVDA,...
fetched 0/1 symbols; 0 without a cap figure
  "n_entries": 0,
  "out": "state/h323/entries_2026-12-14.json",
```
It then committed `state/h323/entries_2026-12-14.json` with `"entries": []` on main (01:04:18Z).

## Why the job stays green
1. Screen step is `set -uo pipefail` with **no `-e`**; the trailing `echo "exists=false" >> $GITHUB_OUTPUT"` returns 0 and masks any Python failure.
2. An empty entry list is a valid artifact and is committed.
3. The step's own `tickers count: 226` line reads as correct.

## Second rule gap
The frozen rule (header + `docs/preregistration/EQUITY_MR3D_FORWARD_2026-12-14.md`) includes a 10-day earnings blackout, but the workflow never passes `--earnings`, so `earnings_dates=None` and the blackout loop is a no-op on every run. `--caps` is also not passed (fallback: one `yf.Ticker(...).fast_info` network call per symbol).

## Consequence
The pre-registered clock opened 2026-12-14; the kill rule needs ≥70 closed trades at PF<1.05. Every scheduled run from 2026-12-15 21:30Z onward will commit another `n_entries: 0` file, so the instrument never emits and can never resolve — a refutation test that silently measures nothing.

## Fix shape (workflow only; no rule/threshold change)
- one ticker per line: `printf '%s\n' "$TICKERS" | tr ',' '\n' > /tmp/h323_tickers.txt`
- `set -euo pipefail` in the Screen step; assert `fetched == requested` (or ≥200) and fail the step; don't commit an entries file when `fetched == 0`.
- supply `--earnings` so the frozen blackout applies (or record explicitly in the pre-registration that it is not applied).
- treat `state/h323/entries_2026-12-14.json` as an artifact of this bug, not a screen result.

## Related
- PR #2343 `fix(provenance): export gate_problems ...` — reviewed this tick, OPEN, MERGEABLE/CLEAN, all checks green (comment 7719573158).
- PR #2341 — merged 00:34:25Z, runtime-validated run 49435074083 (`sports_polled: 2`, `events_captured: 3`, `pinnacle_missing: 0`, `clv_rows: 6`, 1 credit; comment 7719593773).
- `#2290` check-streamer 7th red run 49434893404 (comment 7719583599).
