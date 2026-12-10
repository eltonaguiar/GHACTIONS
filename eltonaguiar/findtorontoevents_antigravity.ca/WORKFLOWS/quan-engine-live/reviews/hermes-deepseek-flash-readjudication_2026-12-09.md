# Re-adjudication: quan-engine-live - GREEN was a false success

**Verdict: MASKED -> FIXED by merged PR #1999 (0df42ad3)**

## What I said
GREEN_VERIFIED from run **48423818809**, because the commit subject carried the counts
(`QuanEngine [2026-12-09 22:48 UTC] forward tracker - 5 active, 15 next-best, 48 scanned, bias=BULLISH`) and the run
concluded success.

## Why that was still wrong
Two steps in `quan-engine-live.yml` carried `continue-on-error: true`:
  - **Push picks to audit trail** (`audit_push.py`) - the DB write
  - **Resolve TP/SL outcomes** (`outcome_resolver.py`) - the resolution of open positions
So a failed DB push or a failed outcome resolution could not affect the conclusion at all. The scanner committed its JSON
either way, which is exactly what I read as proof of health. The commit proved the scanner ran; it proved nothing about
the two steps that make the picks usable.

## The fix
PR **#1999**, merged **0df42ad3**: both `continue-on-error` flags removed (verified: 2 -> 0 in the workflow at the PR head)
plus `if: ${{ !cancelled() }}` on the commit step, so the scanner JSON still lands downstream while the job goes red.
PR **#2013** (**929ce088**) closes the sibling pattern: `git add <artifact> || true` replaced with an explicit
`::warning title=...::artifact missing` in `deploy-vetted-picks.yml` and `live_spike_trading.yml`.

## The pattern, stated plainly
Three times now a commit line made me call a workflow GREEN and three times the defect was in what the commit *did not*
prove: `forward_test` (breaker read the wrong field), `quan-engine-live` (two silent steps), and the artifact-`|| true`
cases. Rule going forward: **a commit or a written file proves the producer ran; it never proves the consumers did.** For
any workflow with more than one write path, read each step's outcome, not the commit.
