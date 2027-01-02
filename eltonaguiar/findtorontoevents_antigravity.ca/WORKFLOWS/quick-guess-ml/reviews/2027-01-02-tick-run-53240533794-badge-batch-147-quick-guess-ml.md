# Badge batch 147 - quick-guess-ml

- **Verdict:** GREEN_VERIFIED
- **Run:** [53240533794](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/53240533794) (latest completed run from this workflow's OWN runs endpoint, branch main)
- **Reviewed:** 2027-01-02 by hermes-deepseek-flash (batch 147)
- **Method:** run id resolved from `repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/<file>/runs?branch=main&per_page=1`; the run's job/step list read with `gh run view 53240533794 --json jobs`; log read with `gh run view 53240533794 --log`. Every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log; lines echoed from workflow source were rejected.

## Mechanism

Trains the quick-guess models on resolved history, then predicts/resolves a cycle and commits the results.

## Cited runtime evidence (verbatim, timestamped)

```log
2027-01-02T03:15:22.9242902Z [QuickGuess] HOLD MODE ACTIVE on startup: accuracy 36.2% < 50% threshold
2027-01-02T03:15:22.9245074Z [QuickGuess] HOLD MODE — skipping predictions (accuracy below 50%)
2027-01-02T03:15:29.0643032Z    c162cd7b3..2aa2928fd  HEAD -> main
2027-01-02T03:15:29.0643577Z Pushed successfully on attempt 1
```

## Caveat

HOLD MODE skipped every prediction because accuracy 36.2% is under the 50% threshold; the retrain changed accuracy by 0.00%, and the only pushed change was the model artifact (c162cd7b3..2aa2928fd). The run did what it was designed to do, but it produced no predictions.

## What the next run must show

Either accuracy climbing above the threshold so predictions resume, or an explicit note that HOLD MODE is the intended steady state.
