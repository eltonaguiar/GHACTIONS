# copy-trader-intelligence — GREEN_VERIFIED

**Run:** 48380038165 (2026-12-09T18:57:16Z, `schedule`, `main`, conclusion: success)

## Cited log

```
docs/strategy_hub/strategies_hub.json
docs/strategy_hub/strategies.html
docs/strategy_hub/strategies.json
docs/strategy_hub/drilldown_v4.html
docs/strategy_hub/all_trades.csv
docs/strategy_hub/trade_log.csv
Pushed 0ea5c9f28 on index-only attempt 1
```

## Why the file list is the evidence

This row is the largest consumer of runner minutes in the corpus (**6,750 min/month**) and its value depends
entirely on whether the strategy-hub artefacts it writes are published. The log names every artefact written and
then the push that carried them (`Pushed 0ea5c9f28 on index-only attempt 1`), so the chain `workflow → file →
reader` is closed at the file level: these are the files the hub page reads.

## Caveat

`index-only` describes the push shape (a rebase that only moves the ref), not a partial upload, but it is a
poorly worded line: a reader could take it to mean "only some files were pushed". The preceding file list is what
rules that out.

## What the next run must show

The same artefact list plus a pushed commit hash. If the list ever shrinks, that is the signal worth chasing —
fewer files written means the hub is losing inputs, not that the job improved.
