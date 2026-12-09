# Adjudication: academic-strategies-daily
**Verdict: MASKED** (settles MASKED vs SILENT_FAILURE) · Run **48311306009**, log read.
The run commits `[main 725e95a0] feat(academic): daily emit + merge into active_picks.json [skip ci]`, so the eight-class
daily emit works for most classes. But one whole asset class is dead and the job stays green:
    [alpha_engine.eight_class_flagship_strategies] BOND flagship failed: No module named 'alpha_engine.bond_real_rate_momentum'
Plus repeated `yfinance HTTP Error 404: quoteSummary ... Quote not found for symbol` for at least two symbols.
So: MASKED, not SILENT_FAILURE - other classes' success hides the missing BOND module. Fix: land
`alpha_engine/bond_real_rate_momentum.py` or drop BOND from the flagship list explicitly.