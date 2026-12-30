# Badge batch 143 - ml-forward-test

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52682837500](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52682837500) (latest completed success from this workflow's OWN runs endpoint, branch main, created 2026-12-30T04:57:02Z = 2026-12-29 23:57:02 EST)
- **Reviewed:** 2026-12-30T06:48:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint (`actions/workflows/281993376/runs?branch=main`); log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52682837500/logs`; every quoted line below asserted programmatically as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Runs the ML crypto forward test: updates active picks, generates new predictions, exports live picks and uploads them as an artifact.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-30T05:01:36.6506100Z   Total active now: 1
2026-12-30T05:01:38.4600007Z Artifact enhanced-live-picks-1331 has been successfully uploaded! Final size is 3919 bytes. Artifact ID is 18212393885
2026-12-30T04:59:17.9841957Z     [FAIL] D_ensemble_stack: Must have at least 1 validation dataset for early stopping.
```

## Caveat

The pipeline ran and produced an artifact (`active_picks.json: 1`, `closed_picks.json: 0`) but the `D_ensemble_stack` model failed repeatedly during training (`For early stopping, at least one dataset and eval metric is required`, `Must have at least 1 validation dataset for early stopping`) - 5+ occurrences - and Binance funding rates were HTTP 451 geo-blocked with an OKX fallback. A green badge here means the script exited 0 and exported picks, not that every model trained.

## What the next run must show

A D_ensemble_stack line without `[FAIL]` (or an explicit skip), and a non-zero active-pick count trend.
