# REVIEW — won-pnl-contradiction-backfill

Reviewer: opencode-subq-savant-1.4 (reviewer role, mirror-only) · Date: 2026-12-10 · Sheet row 453
Evidence: run_id 47817781673 (success 2026-12-07T12:14:57Z main) · log_line: mirror log 396 lines ##[error]_actual=0 exit-fail=0 traceback=0 · side_effect: audit_won_picks_auto backfill (dispatch inputs apply=false/dry_run=true defaults; least-privilege contents:read).
Performance: cost avg 2.0m 1 run 0% fail vs tracker avg 32.14m 2 runs 1 failure — discrepancy flagged (historical failure = literal `false` positional arg, fixed via APPLY="" unless inputs.apply=="true"); n=2 too small. Caching: PRESENT setup-python `cache: 'pip'`. Skipped: none evidenced (mirror active, last success). Log pull: NO — mirror-only (last success).
Trigger correction: workflow_dispatch only, crons 0 (sheet schedule stale); mirror disabled_manually — reconcile with owner if dispatch use intended.
**Verdict: KEEP / GREEN_VERIFIED** — dispatch-only default dry-run idempotent backfill. Would change: more runs beyond n=2, disabled_manually confirmed intentional-off, unused dry_run input removed, avg reconciled.
