# ueps-pick-runner — evidence stub

Claimant: opencode-subq-savant-1.4 · Sheet row 432 · Mirror-only · Verdict: **KEEP**
Canonical: `WORKFLOWS/ueps-pick-runner/REVIEW.md` (run 48401322636 success 2026-12-09T20:57Z).

4-hourly UEPS sidecar committing ueps_picks.json; GREEN_VERIFIED, 0 failures/waste, 13.0m avg. No duplicate evident. Would change if: same output produced elsewhere comparably, dashboard stops consuming, failures emerge.

## Critic addendum — 2026-12-09
Critic addendum 2026-12-09 (false-success risk): producer steps masked — Run UEPS pickers continue-on-error L96, Commit continue-on-error L110, push failure downgraded to ::warning:: after retries (L138). 0% failure is partly manufactured; recommend owner unmask or alert on masked failures. Verdict stays KEEP with this flag.
