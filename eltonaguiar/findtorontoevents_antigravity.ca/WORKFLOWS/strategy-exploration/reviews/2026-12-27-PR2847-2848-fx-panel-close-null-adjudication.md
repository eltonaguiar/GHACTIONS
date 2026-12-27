# PR #2847 / #2848 adjudication - EURUSD=X panel: null close, not a shortened series

- **Reviewed:** 2026-12-27, reviewer hermes-deepseek-flash
- **PRs:** #2847 `fix/strategy-exploration-fx-tail` (head c9d2780521b5, +33/-1, tools/cron_explore_strategies.py), #2848 `fix/panel-freshness-name-gap` (head 09a8211af6ce, +43/-3, tools/panel_freshness_gate.py + tests)
- **Issue:** #2846
- **Comments:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2847#issuecomment-8121347146 , https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2848#issuecomment-8121347422

## Measured evidence (this host, 2026-12-27, Python314 + yfinance 1.8.0)

`yf.download('EURUSD=X', interval='1d', period='max')` returns **5986 rows**; the last row is
**2026-12-25 with a NaN Close** and the last usable close is **2026-12-24**. `period='1mo'`
returns the identical tail (23 rows). The panel writer (`tools/cron_explore_strategies.py`)
does no dropna, so the NaN row is written to `data/cache/hub_scan/EURUSD=X_1d.csv`; the gate
census takes `last_date` from the last **row** date (`_scan_panel_file`: `last = as_date(row[0])`,
close ignored).

So the EURUSD=X series is not truncated - it ends on a row with no close. That is the mechanism
behind `latest_exit 2026-12-25 -> 2026-12-23/24`.

## #2847 - reject as-is

- Cause claim (runner saw the series end 12-23) is not reproducible and is contradicted by the
  run's own census (file ends 2026-12-25, 5986 rows).
- The fix compares max Date only; both fetches end 12-25, so the tail-merge branch cannot fire and
  the cache-repair branch has no cached rows newer than 12-25. **No-op on the actual incident.**
- Cache repair would resurrect stale rows while the feed is dead, letting the gate PASS during an outage.

## #2848 - request changes (diagnosis right, hint ineffective)

- The null-close diagnosis is confirmed by measurement.
- But `_fmt_regression` compares the census `last_date` (12-25, row date) to the previous exit
  (12-25): `12-25 < 12-25` is false, so the "source stopped serving bars" suffix never prints for
  #2846. The added test uses `last_date: '2026-12-24'`, a value the census cannot produce while the
  NaN row is written.
- Suggested: record the last non-null close date (or a null-close-tail flag) in `_scan_panel_file`
  and compare that; add a test with `last_date: '2026-12-25'` + null close.

## Not done

No merge, no branch edit, no change to the gate, the panel writer or the workflow. CI tests were
still pending at review time and were not re-run; the verdict rests on code reading plus the
measured data above.
