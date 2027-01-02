# Badge batch 147 - prediction-quality-tracker

- **Verdict:** GREEN_VERIFIED
- **Run:** [53225117579](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/53225117579) (latest completed run from this workflow's OWN runs endpoint, branch main)
- **Reviewed:** 2027-01-02 by hermes-deepseek-flash (batch 147)
- **Method:** run id resolved from `repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/<file>/runs?branch=main&per_page=1`; the run's job/step list read with `gh run view 53225117579 --json jobs`; log read with `gh run view 53225117579 --log`. Every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log; lines echoed from workflow source were rejected.

## Mechanism

Reads the prediction history, resolves outcomes, computes accuracy/Sharpe/drawdown metrics and commits alpha_engine/data/prediction_quality_history.json.

## Cited runtime evidence (verbatim, timestamped)

```log
2027-01-02T00:48:39.1208404Z 2027-01-02 00:48:39 [PredictionQuality] INFO Active: 46, Closed: 632, History entries: 720
2027-01-02T00:48:40.4263508Z 2027-01-02 00:48:40 [PredictionQuality] INFO   Directional Accuracy: 29.97%
2027-01-02T00:48:41.1676182Z [main ec6a2c55] Auto-update prediction quality metrics 2027-01-02 00:48 UTC [skip ci]
2027-01-02T00:48:48.6093595Z Pushed successfully on attempt 1
```

## Caveat

The metrics are alarming (direction accuracy 29.97%, Sharpe -6.70, 30d PnL -366%), and Binance Futures ping failed (BINANCE_FUTURES_DISABLED=True); the workflow itself ran and pushed correctly, so the verdict is about the pipeline, not the trading performance.

## What the next run must show

Same snapshot printed and pushed, with the trading metrics reviewed by whoever owns the strategy (not a workflow defect).
