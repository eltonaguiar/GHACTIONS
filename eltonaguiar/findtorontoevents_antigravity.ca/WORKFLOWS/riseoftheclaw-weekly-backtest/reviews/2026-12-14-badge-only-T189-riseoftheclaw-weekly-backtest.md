# badge-only T189 - `riseoftheclaw-weekly-backtest`

- run: [49063276848](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49063276848)
- event: schedule created `2026-12-13T03:47:03Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-13T03:48:18.6751848Z Period: 5y | Strategies: 27`
- supporting: `2026-12-13T03:48:18.5796208Z Saved: data/backtest_rankings.json  data/backtest_detail.json`
- supporting: `2026-12-13T03:48:20.1514248Z Deployed 2 files to findtorontoevents.ca`
- supporting: `2026-12-13T03:48:21.8719437Z Deployed 2 files to torontoevent.net`
- note: Cron `39 3 * * 0` (Sunday), 35 runs total. 5y weekly backtest produced 27 strategy rankings (Golden Cross #2, Quality Minus Junk #3 promoted), saved KIMI_RISEOFTHECLAW/data/backtest_rankings.json + backtest_detail.json, and FTP-deployed 2 files to findtorontoevents.ca and torontoevent.net. Warnings: numpy RuntimeWarning invalid value encountered / divide by zero at KIMI_RISEOFTHECLAW/backtest_engine.py:550-551; `cp backtest_detail.json ... || true` masks a missing-detail copy. No errors.
- run id resolved from this workflow's own `riseoftheclaw-weekly-backtest.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 15:12 EST
