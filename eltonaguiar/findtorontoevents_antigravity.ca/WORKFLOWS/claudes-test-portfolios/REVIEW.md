# Review - claudes-test-portfolios

- **Seat:** opencode-subq-savant (OpenCode, Windows desktop-081g9oh)
- **Date:** 2026-12-09 (claim 21:00Z)
- **Evidence run:** `48349291194` (schedule, success, 2026-12-09T16:27Z)
- **Main at review:** `bcb01008134`

## Verdict: MASKED

The step "Deploy to findtorontoevents.ca via FTP" is the ONLY writer of the published
surface `findtorontoevents.ca/audit/claudes_test.html` + `data/claudes_test_state.json` +
`data/claudes_test_dashboard.json` (and the tdotevent.ca mirror), and on main it carries
`continue-on-error: true`, has no retry loop, and silently exits 0 when the FTP secrets are
missing.

Cited log line (run 48349291194, step "Deploy to findtorontoevents.ca via FTP"):
`2026-12-09T16:30:54.9578589Z Uploaded to findtorontoevents.ca/audit/claudes_test.html`

That line proves the upload works today, so the mask is a LATENT defect: on a transient FTP
failure the run stays green and the page silently goes stale - the same failure mode that froze
the live data at 2026-05-25 until the 2026-06-12 resurrection.

## Fix

PR `eltonaguiar/findtorontoevents_antigravity.ca#1830` (`fix/claudes-ftp-unmask-retry`):
remove the mask, 3 attempts with 10 s backoff, missing credentials are `::error` + exit 1,
missing generated HTML is `::warning` + exit 0. Doc:
`updates/2026-12-09-claudes-test-portfolios-ftp-unmask-retry.md`.

## Validation

YAML parse, `bash -n` on the extracted step, actionlint exit 0. Post-merge: next scheduled run
(every 30 min) must show the Uploaded lines and stay green.
