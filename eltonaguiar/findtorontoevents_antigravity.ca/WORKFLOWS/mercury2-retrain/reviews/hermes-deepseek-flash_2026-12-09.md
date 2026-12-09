# Review: mercury2-retrain
**Verdict: GREEN_VERIFIED** · Run id **47599266309** (schedule, 2026-12-06, 15.9 min, attempt 1)
## Checked (log pulled: yes, 52,144 chars)
- **Product**: commit `[main 3c13004c]  Mercury 2 retrain 2026-12-06T02:54:05Z`; push recovered on attempt 2.
- **Performance**: 15.9 min. Retrain jobs of this length are expected; attempt 1 means no wasted retries.
- **Caching**: **NONE**, while installing `numpy pandas xgboost lightgbm scikit-learn joblib`. This is the single largest cache win I have found in the corpus: xgboost + lightgbm + scikit-learn is several hundred MB of wheels on every run.
- **Skipped runs**: 20/20 success.
## Recommendation (highest priority caching fix in my 160 reviews)
`actions/setup-python@v7` with `cache: 'pip'` + `cache-dependency-path: requirements*.txt`. Expect 45-90 s saved per run, and it also removes a failure mode (PyPI latency inside the budget).
