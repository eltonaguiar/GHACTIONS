# Badge batch 6 - optimize-score-thresholds - 2026-12-31

- **Verdict:** GREEN_VERIFIED
- **Run:** 52892345815 (newest on main; conclusion success, created 2026-12-31T03:14:42Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow optimize-score-thresholds.yml --branch main`; log read with `gh run view 52892345815 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
2026-12-31T03:15:31.9480653Z Wrote context rankings to data/context_rankings.json
2026-12-31T03:15:32.6453668Z Wrote thresholds to data/score_thresholds.json
2026-12-31T03:15:33.4843038Z [main 1ec1e40c] auto: update context rankings and score thresholds [skip ci]
2026-12-31T03:15:41.1391783Z Pushed successfully on attempt 1
```

## Mechanism

Rebuilt context rankings, walk-forward results and score thresholds (3500 picks, 35 windows), committed as 1ec1e40c and pushed on the first attempt. Caveat recorded, not a verdict change: BOND and FUTURES have n=0 (thresholds 50/50 with PF 0.00), and CRYPTO PF=43.70 / JUPUSDT PF=132.28 rest on n=17 and a handful of trades.

## Next run must show

A run where BOND/FUTURES have non-zero n, or where the small-sample PF outliers are shown to be stable.
