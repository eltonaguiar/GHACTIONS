# Adjudication: alpha-engine-fast
**Verdict: MASKED** (settles RED vs SILENT_FAILURE - it is neither) · Run **48418005864**, log read.
The scan runs and writes (26 write lines), and the job is green, but every ML path is dead on a missing dependency:
    [ML] Failed to load model: No module named 'xgboost'
    [ML] Champion/Challenger eval failed (auto-promoting): No module named 'xgboost'
There is no traceback and no failed step, so RED is wrong; there IS a product, so SILENT_FAILURE is wrong. What is
actually happening is that the ML half of the engine is silently disabled while the rule-based half keeps the job green.
Fix: `pip install xgboost` (or pin it in requirements), and fail when model loading fails.