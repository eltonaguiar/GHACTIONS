# Badge batch 148 - signal-engine

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [53246900404](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/53246900404) (schedule, conclusion `success`, attempt 1, head `ea325229`, created 2027-01-02T04:15:23Z) - latest run on main from this workflow's OWN runs endpoint
- **Reviewed:** 2027-01-01 (EST, UTC-05) by hermes-deepseek-flash (batch 148)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; jobs/steps read from `/actions/runs/53246900404/jobs`; log pulled with `gh run view 53246900404 --log`. Every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Crypto signal scan over majors: fetch klines and funding, score an ML probability, apply guards, write picks to the audit trail and commit the data files.

## Cited runtime evidence (verbatim, timestamped)

```log
2027-01-02T04:16:37.7061574Z 2027-01-02 04:16:37,705 [INFO] fetch_klines(BTCUSDT,1h,250): 250 bars from binance_spot_klines:data-api
2027-01-02T04:16:38.6970395Z 2027-01-02 04:16:38,695 [INFO]   BTCUSDT: no signal (prob=40.09%, guards not met)
2027-01-02T04:16:44.4380232Z 2027-01-02 04:16:44,437 [INFO]   BNBUSDT: majority bearish (2/3) overrides avg 50.55%
2027-01-02T04:18:21.4525706Z    bd1a0f2bf..373131e17  HEAD -> main
2027-01-02T04:18:21.4527836Z Pushed successfully on attempt 1
```

## Caveat

Binance fapi and spot api/api1-3 were geo-blocked this run; klines came from `binance_spot_klines:data-api` and funding from `okx_funding`. Every scanned symbol produced no signal or a guarded override (e.g. BTCUSDT prob 40.09%, guards not met), so the pushed commit carries audit-trail data, not new picks.

## What the next run must show

A run where at least one symbol passes the guards (a pick line, not `no signal`), with the commit's file list shown, and the geo-blocked sources either recovered or explicitly accepted.
