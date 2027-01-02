# Badge batch 148 - traditional-test-portfolios

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [53190153004](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/53190153004) (schedule, conclusion `success`, attempt 1, head `d50a7cd6`, created 2027-01-01T19:46:54Z) - latest run on main from this workflow's OWN runs endpoint
- **Reviewed:** 2027-01-01 (EST, UTC-05) by hermes-deepseek-flash (batch 148)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; jobs/steps read from `/actions/runs/53190153004/jobs`; log pulled with `gh run view 53190153004 --log`. Every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Runs traditional test portfolios 5-8 (forex carry, stocks dividend, all-weather benchmark, copy-trader forex best), saves state+results and commits them behind hub-vintage and source-reversion guards.

## Cited runtime evidence (verbatim, timestamped)

```log
2027-01-01T19:47:55.3442247Z   [P6] Dividend income accrued: $0.8448 (total: $661.13)
2027-01-01T19:47:56.0021181Z [main dd2ba28f] Auto-update traditional portfolios 2027-01-01 19:47 UTC [skip ci]
2027-01-01T19:48:02.1564205Z    92548331f..3d5d618c7  HEAD -> main
2027-01-01T19:48:02.1565462Z Pushed successfully on attempt 1
2027-01-01T19:48:00.9613799Z hub-vintage-guard: OK local hub 2027-01-01T12:38:45.153575+00:00 >= origin/main 2027-01-01T12:38:45.153575+00:00
```

## Caveat

The comparison table's Total Return spans -100.00% to +13.83% across the four books (one book appears wiped out) — a data/book-quality question for the owner, not a run failure. yfinance emits `Ticker.fast_info` deprecation warnings.

## What the next run must show

The per-portfolio equity table and the same guard lines, with the -100% book explained (real loss vs missing-price artifact).
