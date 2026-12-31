# Badge batch 146 - correlation-monitor

- **Verdict:** GREEN_VERIFIED
- **Run:** [52918454542](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52918454542) (latest completed run from this workflow's OWN runs endpoint, schedule, branch main, conclusion success, created 2026-12-31T06:47:52Z (2026-12-31 01:47:52 EST), head 852b508, attempt 1)
- **Reviewed:** 2026-12-31 03:41 EST by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's own runs endpoint (`/actions/workflows/<id>/runs`, file `.github/workflows/correlation-monitor.yml`); whole-run log archive fetched once (`GET /actions/runs/52918454542/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Loads active picks, fetches daily klines, computes pairwise correlation and a diversification score, commits the report.

## Cited runtime evidence (verbatim)

```log
[CORR] 22 active picks loaded
[CORR] Avg pairwise correlation: 0.8847
[CORR] Report saved to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/correlation_report.json
Pushed successfully on attempt 1
```

## Caveat (measured, not assumed)

The HIGH_RISK alerts (avg BTC correlation 0.89, 10 pairs > 0.8) are the monitor's intended output, not a failure. `Binance Futures ping failed - BINANCE_FUTURES_DISABLED=True` did not stop the kline fetch (5 symbols got returns).

## What the next run must show

The same report/commit path, with the correlation alerts still surfaced.
