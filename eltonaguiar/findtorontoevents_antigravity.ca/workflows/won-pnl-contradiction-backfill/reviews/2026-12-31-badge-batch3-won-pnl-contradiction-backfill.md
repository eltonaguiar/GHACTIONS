# Badge batch 3 - won-pnl-contradiction-backfill - 2026-12-31

- **Verdict:** GREEN_VERIFIED (confirmed)
- **Run:** 47817781673 (newest on main; conclusion success, workflow_dispatch, created 2026-12-07T12:13:10Z, head 0d1a8d93)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow won-pnl-contradiction-backfill.yml`; log read with `gh run view 47817781673 --log`; lines asserted verbatim.

## Cited runtime evidence (verbatim)

```log
DRY RUN MODE: no --apply passed, report only, no DB writes
WON picks with negative PnL: 0
Database is clean
Report written to reports/won_pnl_contradiction_dryrun_20261207_1214Z.json
Artifact won-pnl-report has been successfully uploaded! Final size is 323 bytes.
```

## Mechanism

Dry run against the live stocks DB: it connected, found 0 WON picks with negative PnL, wrote the report and uploaded the artifact. So the DB path works and there is nothing to correct today. It has only ever run in dry-run mode, so the --apply branch is unproven.

## Next run must show

If a contradiction appears: a run with --apply that actually corrects rows (the apply path has no run evidence yet).
