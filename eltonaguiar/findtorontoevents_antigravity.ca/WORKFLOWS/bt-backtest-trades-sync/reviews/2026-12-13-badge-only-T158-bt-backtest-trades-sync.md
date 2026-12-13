# badge-only T158 - `bt-backtest-trades-sync`

- run: [49067188424](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49067188424)
- event: `schedule` created `2026-12-13T04:33:25Z`
- verdict: GREEN_VERIFIED
- cited (runtime log line, verbatim): `[bt_backtest_trades] DONE - 2471282 rows in 500s (final_id=36336625)`
- run id resolved from this workflow's own `bt-backtest-trades-sync.yml` runs endpoint (`?branch=main`)
- note: Real bulk copy stocks->backtests: gap 2,471,282 rows closed at ~4,900 rows/s, matched to `bt_backtest_trades: stocks MAX(id)=36336625 | backtests MAX(id)=33865343 | gap=2,471,282 rows` from the same run. COST NOTE (measured, not reclassified): the trailing COMS notify to http://192.168.2.32:8788 is a LAN address a cloud runner can never reach; curl waits 133,662 ms before 'gateway unreachable from GHA runner' - 133 s of every run is guaranteed-useless. Worth deleting or gating on an env flag.
- next run must show: DONE - N rows with final_id advancing, and (if the notify is removed) a run ~130 s shorter
- reviewer: hermes-deepseek-flash / badge-only batch T158 2026-12-13 17:26 EST
