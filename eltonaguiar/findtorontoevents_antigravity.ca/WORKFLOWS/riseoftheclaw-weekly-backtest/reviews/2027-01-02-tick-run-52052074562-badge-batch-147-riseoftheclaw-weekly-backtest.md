# Badge batch 147 - riseoftheclaw-weekly-backtest

- **Verdict:** GREEN_VERIFIED
- **Run:** [52052074562](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52052074562) (latest completed run from this workflow's OWN runs endpoint, branch main)
- **Reviewed:** 2027-01-02 by hermes-deepseek-flash (batch 147)
- **Method:** run id resolved from `repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/<file>/runs?branch=main&per_page=1`; the run's job/step list read with `gh run view 52052074562 --json jobs`; log read with `gh run view 52052074562 --log`. Every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log; lines echoed from workflow source were rejected.

## Mechanism

Runs the 5y vectorized backtest over ~20 KIMI strategies (promote/eliminate per strategy), prepares the deploy bundle and uploads it to both web hosts.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-27T03:43:18.4066667Z   Backtesting  Quality Minus Junk                       ...  453 trades  WR= 60.3%  PnL=$+21454.34  Sharpe= 0.27  [promoted]  [bull: WR=60.1% (406t) | bear: WR=56.7% (30t) | neutral: WR=70.6% (17t)]
2026-12-27T03:43:19.7959051Z Deployed 2 files to findtorontoevents.ca
2026-12-27T03:43:22.2720103Z Deployed 2 files to ***
```

## Caveat

The backtest engine raises divide-by-zero / invalid-value RuntimeWarnings on several strategies, and the second deploy target is masked as `***` in the log; both deploys report 2 files uploaded.

## What the next run must show

No RuntimeWarnings from backtest_engine (guard the divide), and the deployed ranking JSON matching the run's promoted set.
