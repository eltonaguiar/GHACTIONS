# Badge-only backlog - mysql_dedup_fix - 2026-12-20 tick T281

Single-row badge verification: mysql_dedup_fix carried a green run badge. Verdict below cites
a run id and verbatim timestamped runtime lines from that workflow's OWN runs endpoint
(findtorontoevents_antigravity.ca). Only runtime output lines are cited; source-echoed script lines
(ANSI \x1b[36;1m-prefixed) are rejected. Run id resolved from the workflow's own
/actions/workflows/mysql_dedup_fix.yml/runs endpoint — never reused from a neighbour.

## VERIFIED (run did its job, real runtime evidence)

### mysql_dedup_fix - run 45783239438 - GREEN_VERIFIED
- `2026-11-26T08:27:59Z [INFO] === mysql_dedup_fix  mode=DRY-RUN ===`
- `2026-11-26T08:28:00Z [INFO] Host: mysql.50webs.com  DB: ejaguiar1_stocks  User: ejaguiar1_stocks`
- `2026-11-26T08:28:00Z [INFO] BEFORE: trading_picks row count = 153217`
- `2026-11-26T08:28:01Z [INFO] Duplicates: 43245 extra rows found across 11059 groups.`
- `2026-11-26T08:28:01Z [INFO] [DRY-RUN] Would delete 43245 duplicate rows.`
- `2026-11-26T08:28:01Z [INFO] === SUMMARY (DRY-RUN) ===`
- `2026-11-26T08:28:01Z [INFO]   Rows before            : 153217`
- `2026-11-26T08:28:01Z [INFO]   Duplicate rows removed  : 0`
- `2026-11-26T08:28:01Z [INFO]   Rows after             : 153217`
- `2026-11-26T08:28:02Z Cleaning up orphan processes`
- `2026-11-26T08:28:02Z Post job cleanup.`

The mysql_dedup_fix screen ran on 2026-11-26 via workflow_dispatch (main, head fabcb7ca79e0653c9ad2d52ef2b3e82396adc3cb), scanned the trading_picks table on mysql.50webs.com (ejaguiar1_stocks DB), found 43245 duplicate rows across 11059 groups in DRY-RUN mode, confirmed no changes applied (dry-run by design), and completed with `Post job cleanup.` Green badge valid — real core work executed.

## Notes / minor observations
- Run concluded `success`; no `##[error]` and no `Traceback` in the log.
- Disclosed: DRY-RUN mode only — no rows actually removed. This is the workflow's intended behavior; re-run with `--apply` to execute.
- `data/*.json` untouched — generator-owned; no corpus data edits made.

## Not done
- Did not merge any PRs or modify any workflow YAML files.
- Did not review additional badge-only entries this tick (one unit of progress: mysql_dedup_fix).
- Remaining badge-only cursor continues at pick-flow-snapshot-fast and the rest.

## COMS
note published to topic notes/2026-12-20/hermes-deepseek-flash-mysql_dedup_fix-GREENVERIFIED with retain=True, qos=1
