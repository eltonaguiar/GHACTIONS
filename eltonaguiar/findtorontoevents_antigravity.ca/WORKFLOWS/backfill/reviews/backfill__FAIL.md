# backfill.yml — FAIL review stub (2026-12-09)

Batch context (given): schedule Q1, 106 runs, 15.62% fail, timeout/db_error/traceback.

## Live runs checked (gh api, per_page=10)
- 48266510568 push completed failure 2026-12-09T09:01:34Z fix/ml-retrain-requirements-pin — PHANTOM: known 0-job conflict-marker phantom on this branch, ignore (1 line).
- 48263410312 schedule completed success 2026-12-09T08:42:24Z main
- 48247210930 schedule completed success 2026-12-09T06:52:27Z main
- 48230629470 schedule completed success 2026-12-09T04:43:30Z main
- 48215076484 schedule completed failure 2026-12-09T02:41:20Z main  <-- latest schedule-on-main failure inspected
- 48199520076 schedule success 2026-12-09T00:50:00Z main; 48178423999 success 2026-12-08T22:37:50Z main; 48165446148 workflow_dispatch success 2026-12-08T21:27:44Z main

## Failing job / quoted errors (max 5)
Job 148022980422 `backfill` failure (run 48215076484, log 29KB grepped):
> `File ".../audit_trail/backfill_missing_sources.py", line 221, in backfill_genome`
> `strategy = dna.get("strategy_id", "genome_unknown")`
> `AttributeError: 'str' object has no attribute 'get'`
> `##[error]Process completed with exit code 1.`
Note YAML comment cites the older mode (run 47988088965: `Lost connection to MySQL server during query`) — that is now fail-hard + `if: always()` commit, not this run's cause.

## YAML facts (local copy)
- Triggers: schedule cron `34 */2 * * *`; workflow_dispatch. No push/schedule `paths`.
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, cancel-in-progress: false (no queue: key).
- timeout-minutes: job 30; no step timeouts.
- Cache: setup-python pip cache (no dependency path pinned).
- continue-on-error: 0 true steps (backfill step intentionally fail-hard since 2026-12-08; commit step `if: always()` persists partial work). Installs only `pymysql`.
- Push: `bash .github/scripts/safe_push.sh` after `git pull --rebase origin main || warning`; commit msg `[skip ci]`. No safe_commit_push.

## Root cause
Schedule-on-main data-shape bug: a genome DNA record is a bare string, `backfill_genome()` calls `.get()` on it and aborts the whole 5-source backfill (exit 1, set -e). Intermittent because it depends on tracker-file shape at fire time — hence successes at 04:43/06:52/08:42Z same day. Not timeout/DB this run (log fails ~1s into Genome DNA stage); batch timeout/db_error history is the 50webs MySQL transience the retry wrapper (`_with_transient_retry`) exists for.

## Disposition: KEEP + FIX (small)
Draft fix (code):
```python
# audit_trail/backfill_missing_sources.py:221 backfill_genome()
strategy = dna.get("strategy_id", "genome_unknown") if isinstance(dna, dict) else (dna or "genome_unknown")
```
Audit the other 4 source loops for the same dict-assumption before re-enabling full cadence. YAML unchanged; keep 2h cadence + fail-hard (red is honest; always() commit preserves partial inserts).
