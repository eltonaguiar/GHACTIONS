# Review - pod-equity-breakout-emit (pod-equity-breakout-emit.yml)

- **Measured:** 2027-01-02 via `/repos/.../actions/workflows` (464 workflows listed): `state=disabled_manually`.
- **Last completed run:** 45923973282 - conclusion `success`, 2026-11-27T01:41:58Z.
- **Previous verdict:** GREEN_VERIFIED from a run badge / prior note without a log review of the current file.
- **Decision:** **BY_DESIGN** - a workflow that is switched off cannot produce a run, so it cannot be green-verified.
  Re-enable it and cite a fresh run id + log line before any promotion.
