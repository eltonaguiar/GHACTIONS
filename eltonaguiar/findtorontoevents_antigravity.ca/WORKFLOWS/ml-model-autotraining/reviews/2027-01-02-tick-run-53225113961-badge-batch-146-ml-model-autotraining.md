# ml-model-autotraining - PROVISIONAL_GREEN
**Run:** 53225113961 (schedule success 2027-01-02T00:47:28Z) - resolved from this workflow's own runs endpoint.
**Review:** 2027-01-02 (badge-only backlog, batch 146). Previous latest/REVIEW.md cited no run id, so the old verdict was badge-only.
**Verdict:** PROVISIONAL_GREEN

**Evidence (verbatim runtime log lines):**
- `2027-01-02T00:52:55.0641531Z Insufficient data: 4/50 signals`
- `2027-01-02T00:52:55.2813865Z Training not needed. Skipping.`

**Next run must show:** either >=50 resolved signals so the training steps actually execute, or the gate is lowered deliberately; today every train step is skipped and nothing is committed, so the green badge proves only that the gate ran.
