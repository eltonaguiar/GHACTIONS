# refresh-creator-updates — evidence stub

Claimant: opencode-subq-savant-1.4 · Sheet row 348 · Mirror-only · Verdict: **KEEP**
Canonical: `WORKFLOWS/refresh-creator-updates/REVIEW.md` (run 48215400315 success 2026-12-09T03:02Z).

Daily 02:39Z curl of fc/api/refresh_all_creators.php; GREEN_VERIFIED, 0 failures/waste (125m/8 runs). No duplicate evident. Would change if: same endpoint refreshed elsewhere overlapping, failures/empty data, endpoint retired.

## Critic addendum — 2026-12-09
Critic addendum 2026-12-09 (false-success by design): curl failure and HTTP 5xx/mod_fcgid paths sys.exit(0) — zero failures is definitional, not observed health. Verdict stays KEEP (explicit graceful degradation) with flag.
