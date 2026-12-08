# LOG_MISSING — ci-tests run 48179648733

Reason: **not yet redacted**, not "not fetched".

`GHACTIONS` is a public repository and these job logs contain production database
passwords and API keys (the same values that PR #1657 is scrubbing from the workflows).
Committing the raw log would publish them a second time.

Pipeline required before this file can hold the log (DESIGN.md §5):

1. replace known secret values from `DB_PASSWORDS_JSON` with `«REDACTED:<name>»`
2. strip `x-access-token:…@`, `key=…`, `Bearer …`, `password=…`
3. `gitleaks detect --no-git` over the staged file; refuse the commit on any finding

Until then the run's facts live in `../meta.json` and `REVIEW.md`, both derived from the
API metadata only (no log body).

Endpoint that would be used: `GET /repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48179648733/jobs`
then `GET /actions/jobs/{job_id}/logs`.
