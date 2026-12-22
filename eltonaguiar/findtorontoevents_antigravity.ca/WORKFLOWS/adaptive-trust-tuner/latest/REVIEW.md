# adaptive-trust-tuner — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 50936281431 (schedule, created 2026-12-22T00:34:12Z, completed 2026-12-22T00:35:18Z, conclusion success, head `f0fa8e9d8d`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22T11:26:00Z

## Cited log lines

```
trust-tuner / scan	UNKNOWN STEP	2026-12-22T00:35:05.2736943Z   ADAPTIVE TRUST TUNER -- Forward Performance Report
trust-tuner / scan	UNKNOWN STEP	2026-12-22T00:35:05.2737900Z   Closed trades analyzed: 411
trust-tuner / scan	UNKNOWN STEP	2026-12-22T00:35:05.2738448Z   Strategies analyzed:    65
trust-tuner / scan	UNKNOWN STEP	2026-12-22T00:35:05.2738846Z   Strategies boosted:     7
trust-tuner / scan	UNKNOWN STEP	2026-12-22T00:35:05.2739198Z   Strategies penalized:   7
trust-tuner / scan	UNKNOWN STEP	2026-12-22T00:35:05.2759782Z   Written to: /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/trust_adjustments.json
trust-tuner / scan	UNKNOWN STEP	2026-12-22T00:35:05.2760573Z   Last updated: 2026-12-22T00:35:05.238747+00:00
trust-tuner / scan	UNKNOWN STEP	2026-12-22T00:35:05.8835183Z [main 63816571] Trust tuner update [skip ci]
trust-tuner / scan	UNKNOWN STEP	2026-12-22T00:35:05.8835867Z  1 file changed, 77 insertions(+), 51 deletions(-)
trust-tuner / scan	UNKNOWN STEP	2026-12-22T00:35:14.6119410Z    36cb834fd..1e5968f9a  HEAD -> main
trust-tuner / scan	UNKNOWN STEP	2026-12-22T00:35:14.6119969Z Pushed successfully on attempt 1
```

## What this establishes

The tuner ran on 411 closed trades across 65 strategies, produced 7 boosts and 7 penalties, wrote `alpha_engine/data/trust_adjustments.json`, committed `63816571` and pushed `1e5968f9a` to main on attempt 1.
The prior PROVISIONAL_GREEN state ("not yet log-reviewed") is resolved. Full evidence in `reviews/REVIEW-EVIDENCE-2026-12-22-trust-tuner.md`.
Caveat: a concurrent bot push (`07cf2cd69b`) and merge (`2e2d7bb9913`) later restored the 2026-12-21T14:42Z content of the file; PR #2563 addresses that class.
