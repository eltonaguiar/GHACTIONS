# Review - picks_dispatch (picks_dispatch.yml)

- **Measured:** 2027-01-02 via `/repos/.../actions/workflows` (464 workflows listed): `state=disabled_manually`.
- **Last completed run:** 48196924975 - conclusion `success`, 2026-12-09T00:43:59Z.
- **Previous verdict:** GREEN_VERIFIED from a run badge / prior note without a log review of the current file.
- **Decision:** **BY_DESIGN** - a workflow that is switched off cannot produce a run, so it cannot be green-verified.
  Re-enable it and cite a fresh run id + log line before any promotion.
