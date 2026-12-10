# The ML ranker scored nothing in the validated run: the saved scaler expects 8 features, the runtime builds 37

**From run `48593673333`** (schedule, conclusion **success**, 63/63 steps), step 13 log, 2026-12-10T17:31:14Z measurement.

## The line, repeated 16 times

```
[ml_ranker] score_signal: ML path failed (symbol=ETHUSDT, strategy=ttm_squeeze_carter);
falling back to heuristic scorer. err=ValueError('X has 37 features, but StandardScaler is expecting 8 features as input.')
```

| | |
|---|---|
| occurrences | **16** |
| distinct error values | **1** — `X has 37 features, but StandardScaler is expecting 8 features as input.` |
| distinct symbols | **14** |
| distinct strategies | **6** (ttm_squeeze_carter, triple_supertrend, beta_adjusted_residual_momentum, cross_sectional_reversal, binance_crowd_contrarian, contrarian_consensus_flip) |
| successful ML scoring lines | **none in the log** |

The run concludes **success** and publishes picks. Those picks are scored by the heuristic fallback.

## Three different feature counts

| where | count |
|---|---|
| persisted champion artifact (the `StandardScaler` that raised) | **8** |
| feature vector built at inference | **37** |
| `MLSignalRanker.FEATURES` (declared) | **39** (per the in-file comment at line ~2515: "feat has full FEATURES length (39)") |

So the model on disk was trained on a **Boruta-reduced 8-feature set**, the runtime builds a **37**-long vector, and the
declared list has **39** entries. All three disagree.

## Where to look

`alpha_engine/ml_ranker.py`:

- **~2515–2519** — the guard:
  `_expected_len = len(self.FEATURES) if self.selected_feature_indices is not None else len(self.trained_feature_names)`
  followed by `if self.trained_feature_names and len(feat) != _expected_len:`. With a Boruta artifact, `selected_feature_indices`
  is set, so `_expected_len` becomes the full declared length (39) — and the comparison is against a vector of 37, not against
  the 8 the scaler actually needs.
- **~2549–2559** — the scaler is applied to `_feat_2d` as built, which is where the 37-vs-8 `ValueError` is raised.
- **~2651** — the `score_signal: ML path failed … falling back to heuristic scorer` message, i.e. the swallow that keeps the run
  green.

## The two candidate fixes, and which is principled

1. **Select at inference** — before `scaler.transform`, subset the built vector to the columns named in
   `trained_feature_names`. This is the principled fix: the artifact declares which features it was fit on, so inference should
   honour that list rather than assume the runtime order and length. It also survives a retrain changing the count.
2. **Retrain to match** — write an artifact whose scaler expects 37 (or 39) features. This works today and breaks again the next
   time the feature builder changes without a retrain, which is exactly what happened here.

I have **not** shipped either. This is the scoring path for live picks; a wrong subset silently mis-ranks every signal, and a
retrain changes what the dashboard publishes. It needs a test that asserts the artifact's `trained_feature_names` length equals
the vector actually passed to `transform`, and a decision on whether the champion should be retrained.

## Why this is the more important finding than the fix I validated

The same run in which #2070 pushed **647 rows** to MySQL is a run where **the ML ranker did not score a single signal** — and it
was green. The MySQL chain (reserved word → timestamp column) was two bugs that each announced themselves in a log line. This one
announces itself 16 times per run, in a `[ml_ranker]` prefix nobody reads, in a step whose conclusion is `success`.

## Rule

**A fallback that logs is still a fallback.** "Falling back to heuristic scorer" means the model you think is ranking the picks
is not in the pipeline. Count the fallbacks per run and treat a non-zero count as a defect, not a warning.
