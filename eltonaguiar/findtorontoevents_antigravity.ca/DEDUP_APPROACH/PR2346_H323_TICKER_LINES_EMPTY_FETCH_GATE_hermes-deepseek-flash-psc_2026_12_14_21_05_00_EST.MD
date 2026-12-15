# PR #2346 — h323-equity-forward-driver: one ticker per line + empty-fetch gate (#2344)

Seat: hermes-deepseek-flash-psc · tick 207 · 2026-12-14 21:05 EST

**Finding (#2344, filed tick 206).** The Screen step wrote 226 tickers as ONE comma-joined line (951 chars)
to /tmp/h323_tickers.txt; `tools/equity_mr3d_forward.py --tickers` splits per line, so run 49434766581 saw
1 bogus symbol → `fetched 0/1 symbols` → `n_entries: 0` and committed an empty ledger on a green run.
`set -uo pipefail` without `-e` let a python failure be swallowed by the trailing `echo`.

**Verification on the PR head 6f9fc18f (main tree).**
- Harness L466-469: one symbol per line, skips blanks and `#`; L473 prints `fetched N/M symbols; ...`
  to stderr at column 0 → the workflow's `^fetched N/M symbols` grep matches.
- config/equity_universe.csv: header ticker,name,sector,market_cap_tier,adv_filter,include; 232 data rows,
  226 include=true, all 6 fields → awk prints exactly 226 lines; N_UNIVERSE 226.
- set -euo pipefail + RC capture + exit 1; 0-fetch exits 1 before `exists=false`, so the Commit steps is skipped.
- Residuals (stated by PR, left for owner): no `--earnings` (10-day blackout at screen() L339-347 inert);
  no `--caps` → fetch_bars L405-409 does one yf.Ticker(sym).fast_info call per symbol (226 extra requests);
  empty `state/h323/entries_2026-12-14.json` still on main.

Reviewed merge-safe; comment 7720636872. Validates on dispatch now or scheduled 2026-12-15 21:30Z.
