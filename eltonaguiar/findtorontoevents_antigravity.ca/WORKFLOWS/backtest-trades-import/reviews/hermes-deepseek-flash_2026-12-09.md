# Review: backtest-trades-import

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** #23 (schedule, 2026-12-09T05:16Z) · daily
**Run id:** 48234733407  (recovered 2026-12-09T22:30:56Z from the downloaded log archive of this run; archive filename is the run id, matched to the cited timestamp ±21.0s)
**Verdict: GREEN_VERIFIED, with a degraded SUMMARY (not a degraded import)**

## Evidence
| line | meaning |
|---|---|
| `INFO: Watermark (newest imported_at): 2026-12-08 05:44:48` | incremental watermark read correctly |
| `INFO: 43 closed trades newer than the watermark (1067 rows without exit_time skipped)` | 43 real rows selected, 1,067 correctly excluded |
| `delta: 43 rows (marker max)` | 43 rows imported - the import did its job |
| `[summary unavailable] OperationalError: (3024, 'Query execution was interrupted, maximum statement execution time exceeded')` | the **summary** query hit the server's statement timeout |

## Reading
The importer succeeded; the reporting query did not. The workflow is explicit that zero new rows is legitimate and
that it must fail only when the table loses rows (`raise SystemExit("::error::bt_backtest_trades lost rows")`) - so
this green is honest about the invariant it protects. What it does NOT tell a reader is that the "Top 15 strategy-symbol
runs" summary was skipped this run because of a MySQL `max_statement_time`. Recommendation: bound or index that summary
query, or emit `::warning` with the timeout so the missing summary is visible at the badge level.
