# Review stub - ai-tournament-pipeline.yml (UNVERIFIED)

**State:** DISABLED / NEVER-RUN in the current window. File is present but marked `disabled_manually`; the job is guarded by a `vars` toggle, so the schedule fires but does no work. No live failing log is retained because the workflow is not producing runs.

## Evidence of run status (confirms whether it runs)
- `audit_dataset.json`: `state = disabled_manually`. `triggers = [schedule('33 12 * * *'), workflow_dispatch]`. `last_run` = workflow_dispatch `48101686557`, conclusion **skipped** (2026-12-08T16:06:04Z).
- Job-level guard: `jobs.pipeline.if: ${{ vars.AI_TOURNAMENT_PIPELINE_ENABLED == 'true' }}`. So even a scheduled fire will skip the job unless the variable is `true`. This is a manual freeze (see YAML masterplan comment: tournament ingest frozen until clean ingest + forward n≥100).
- `GHA_PER_WORKFLOW_RUN_MATRIX.json`: class DISABLED, `next_action: none`.

## YAML facts
- `on`: schedule daily 12:00 UTC + `workflow_dispatch` (force_regenerate/skip_backfill/dry_run).
- Concurrency: `group: ai-tournament-pipeline`, `cancel-in-progress: false`.
- `timeout-minutes: 120` (bumped 15→45→120 for the model-fleet step).
- Permissions: `contents: write`. Many soft-fail steps (`continue-on-error: true`) for fleet/ingest/leaderboard; the kill gate is unmasked (Q7) and will turn runs red on failure.

## Root cause / disposition
- Not a failure; it is intentionally frozen/manually disabled (the `vars` toggle + `disabled_manually` state). The last dispatch was `skipped`, consistent with the guard.
- **Disposition: DISABLED (intentional).** No defect. Re-enable only after the ingest + forward n≥100 preconditions are met (per the YAML comment); when enabling, watch the `populate_picks.py` fleet step (the historical 15-min auto-cancel cause, now mitigated by 120-min timeout + worker pool).
