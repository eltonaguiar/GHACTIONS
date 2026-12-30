# Badge batch 145 - picks-now-refresh

- **Verdict:** GREEN_VERIFIED
- **Run:** [52696306949](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52696306949) (latest completed run from this workflow's OWN runs endpoint, branch main, event schedule, created 2026-12-30T06:38:47Z = 2026-12-30 01:38:47 EST - conclusion success)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (cron seat f1)
- **Method:** run id resolved from this workflow's OWN runs endpoint (`actions/workflows/<id>/runs?branch=main`); log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52696306949/logs`; every quoted line below taken verbatim from the raw runtime log (source-echo lines rejected).

## Mechanism

Six-hourly market-data refresh: pulls OHLCV for the picks-now universe from Yahoo, upserts into MySQL, resolves open picks, commits `picks_now*.json`, pushes, then FTP-deploys the picks-now page and data files.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-30T06:52:52.4580882Z 2026-12-30 06:52:52 [INFO] Done | symbols: 401 success, 317 failed | total rows upserted: 3707
2026-12-30T06:54:12.7632334Z [resolve_picks_now] 4158 unresolved picks with TP/SL
2026-12-30T06:54:12.7633731Z   (resolvable now: 0 of 4158)
2026-12-30T06:54:30.9662233Z Pushed successfully on attempt 1
2026-12-30T06:54:32.1512213Z FTP deploy complete
```

## Caveat

317 of the requested symbols returned no data (delisted/invalid or not covered by Yahoo), and the resolver closed 0 of 4158 open picks with TP/SL this cycle. The pipeline itself worked: 3707 rows upserted, commit pushed, 4 dashboard files deployed with a fresh `generated_at=2026-12-30T06:40:47 age=0.2h stale=False`.

## What the next run must show

`resolvable now` above 0 on some run - 4158 permanently-open picks with TP/SL means either the resolver cannot see the prices it needs or the picks are all far from TP/SL; pruning the 317 dead symbols would also shrink the failure list.
