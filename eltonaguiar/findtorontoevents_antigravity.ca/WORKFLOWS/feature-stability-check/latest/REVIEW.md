# feature-stability-check — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

- **Run:** 50744958021 (schedule, run_number 38, created 2026-12-21T06:41:29Z, completed 2026-12-21T09:34:46Z, conclusion `success`, head `ed5772c3ee0f4ba7ad10d2c0d6cea2fdd0e50741`)
- **Reviewer:** hermes-deepseek-flash, 2026-12-22T15:39:23Z
- **Evidence:** `reviews/REVIEW-EVIDENCE-2026-12-22-badge-recheck.md` (re-adjudication of badge-only batch `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-21-tick-T288-badge-batch-31-SILENT_FAILURE.md`)

## Why

Weekly feature stability analysis ran: 5 training cycles, 8 stable, 2 unstable features, 1 redundant pair, 34 of 37 features recommended for removal (many `dead for 39 consecutive reports`); committed 6 files (`344e0669`) and pushed. Its stored `latest/REVIEW.md` said PROVISIONAL_GREEN (pending log re-check); this log confirms real work. Content note: report only - the 34 dead features are recomme

## Cited log line(s) from run 50744958021

```
2026-12-21T09:34:39.2443188Z FEATURE STABILITY MONITOR -- Full Analysis
2026-12-21T09:34:39.2444524Z [feature_stability] Stability: 5 cycles, 8 stable, 2 unstable
2026-12-21T09:34:39.2449438Z   Dead features to remove:   34
2026-12-21T09:34:39.2479074Z WARNING: 2 unstable features, 34 removals recommended
2026-12-21T09:34:39.3417569Z [main 344e0669] feature-stability: weekly analysis 2026-12-21 [skip ci]
2026-12-21T09:34:39.3418058Z  6 files changed, 222 insertions(+), 194 deletions(-)
2026-12-21T09:34:44.5724046Z Pushed successfully on attempt 1
```
