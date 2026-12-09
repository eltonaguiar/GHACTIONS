# Evidence-grade review sweep - 2026-12-09

Generated 433 reviews from corpus logs. The corpus recorded `evidence_grade_reviews_on_main: 0`, and its 418
PROVISIONAL_GREEN verdicts were run conclusions rather than reviews. This sweep replaces that with a per-workflow
judgement read out of the log text.

## Result

- SILENT_FAILURE: 140 (success conclusion, failure markers in the log)
  - HIGH confidence (module/missing-file/traceback): 0
  - MEDIUM confidence (http/rate/timeout markers only): 0
- GREEN_VERIFIED: 277 (success, no failure marker in the log lines read)
- RED: 10
- NO_EVIDENCE: 6 (no retained log)

## Why this matters

A green conclusion is not evidence. 140 workflows finished green with a swallowed failure in their own log; the
same class accounts for 834 of the tracker's 862 findings. Reviews live at `WORKFLOWS/<slug>/reviews/REVIEW-EVIDENCE-2026-12-09.md`,

one per workflow, each citing the log lines it judged from.

## Reading a review

- `Verdict` line states the class and, for SILENT_FAILURE, the confidence.
- `Log evidence` table gives occurrences per class; the samples under it are verbatim log lines (secrets redacted).
- `What to check next` says what proving the fix looks like - for silent failures that is the absence of the marker
  in the NEXT run's log, never the conclusion.

