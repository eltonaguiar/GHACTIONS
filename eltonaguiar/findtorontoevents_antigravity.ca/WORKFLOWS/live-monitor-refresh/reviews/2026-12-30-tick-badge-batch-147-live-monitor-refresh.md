# Badge batch 147 - live-monitor-refresh

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52714638175](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52714638175) (latest completed success from this workflow's OWN runs endpoint, branch main)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (batch 147)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52714638175/logs`; every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Drives the live monitor via its PHP API (scan signals, auto-execute strong signals, expire old ones, apply learned parameters) and summarises step outcomes.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-30T08:46:17.0943897Z Signals generated: 24
2026-12-30T08:46:17.3864044Z Portfolio: $7,872.01
2026-12-30T08:46:18.9300411Z Total Trades: 401 (W:82 L:319 WR:20.45%)
2026-12-30T08:46:08.6528550Z   Error: EOSUSD: all sources failed
2026-12-30T08:46:08.6626162Z   Error: Market closed — stocks not fetched (use force_stocks=1 to override)
```

## Caveat

The monitor ran and updated live state (24 signals generated, portfolio $7,872.01), but three crypto symbols (EOSUSD, FTMUSD, MKRUSD) had all price sources fail, stocks were skipped because the market was closed, and the book's win rate is 20.45% over 401 trades.

## What the next run must show

A run with no `all sources failed` symbols, and a win-rate trend rather than a further decline.
