# Badge batch 141 - alpha-gainer-capture

- **Verdict:** GREEN_VERIFIED
- **Run:** [52910478726](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52910478726) (latest completed from this workflow's OWN runs endpoint, conclusion success, event schedule, branch main, created 2026-12-31T05:42:56Z, head 5831f076, attempt 1)
- **Reviewed:** 2026-12-31 00:53:56 EST by hermes-deepseek-flash
- **Method:** run id resolved from `/actions/workflows/alpha-gainer-capture.yml/runs` via `gh run list --workflow alpha-gainer-capture.yml`; job log read from `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/jobs/<job>/logs`; every quoted line asserted as a verbatim substring of the raw (ANSI-stripped) log; source-echo lines rejected.

## Mechanism

Fetches USDT tickers, runs three gainer strategies on paper portfolios, saves picks and portfolio state, commits and pushes.

## Cited runtime evidence (verbatim)

```log
[GAINER CAPTURE] Fetched 704 USDT tickers
[GAINER CAPTURE] Strategy 1 (Early Momentum): 0 picks
[GAINER CAPTURE] Strategy 2 (Breakout Continuation): 0 picks
[GAINER CAPTURE] Total: 3 picks across 3 strategies
[PORTFOLIO B] Breakout Continuation: $1998 (-8002 PnL), 640 trades (31% WR), 3 open
[PORTFOLIO C] Top 3 Momentum: $298 (-9702 PnL), 5200 trades (32% WR), 0 open
[main c91b36a] Gainer Capture: 2026-12-31 05:44 [AUTO] [skip ci]
Pushed successfully on attempt 1
```

## Caveat (measured, not assumed)

All 3 picks came from strategy 3; strategies 1 and 2 produced 0. The paper books are deeply negative — portfolio B at $1,998 (-$8,002) on 31% WR and portfolio C at $298 (-$9,702) on 32% WR over 5,200 trades. The run is green because the pipeline completed and pushed; the strategy performance is not.

## What the next run must show

The paper portfolio equity line next to the picks, so the -$8k / -$9.7k book losses are visible in the log and not only in state files.
