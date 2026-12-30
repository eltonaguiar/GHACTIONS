# statistical_validation - RED re-verified (chronic, 2026-12-30)

Queue refreshed first: 1 open PR (#2910, already reviewed), issues #2908 #2902 #2901 #2900 #2892 #2870 #2757.
INDEX lists `statistical_validation` as RED; this tick re-derived the verdict from the workflow's own run.

## Run resolution
- Workflow id for `statistical_validation.yml` resolved from `repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows`.
- Newest completed run on main comes from THAT workflow's own runs endpoint:
  `.../actions/workflows/statistical_validation.yml/runs?branch=main&status=completed&per_page=12`.
- Run **52648023229**, conclusion `failure`, created 2026-12-30T00:41:56Z, job `statistical-validation`.

## Verbatim runtime evidence (run 52648023229, log zip `0_statistical-validation.txt`)
```
2026-12-30T01:26:14.1586690Z ##[error]only 541 signals, need 1000 (pass --min-signals to lower, not recommended)
2026-12-30T01:26:14.2661462Z ##[error]Process completed with exit code 1.
```
Both lines are timestamped runtime lines, not source echoed into the log. Spectral of the failing step is the statistical
validation gate: the job counted 541 signals and the workflow requires 1000.

## Is it a flake?
No. Every completed main run in the last 12 is a failure with the SAME error (counts read from each run's own log):

| run id | created | signal count | threshold |
|---|---|---|---|
| 52648023229 | 2026-12-30T00:41:56Z | 541 | 1000 |
| 52420269631 | 2026-12-29T00:51:18Z | 501 | 1000 |
| 52197148389 | 2026-12-28T00:44:58Z | 533 | 1000 |
| 52033214750 | 2026-12-27T00:43:26Z | 502 | 1000 |

11 of the last 12 completed runs are `failure` (one `cancelled`, 50703299306, 2026-12-21). The earliest failure in the
window is 2026-12-20. So the signal supply (roughly 500-540) is about half the 1000 threshold every day, not a bad day.

## Reading
- This is a real RED, a data-coverage defect (the validator sees ~half the signals it requires), not an infrastructure flake.
- The failure is honest (exit code 1, explicit message), so it is not a silent failure. The risk is a badge showing green
  while the run is red; the badge for this row must not be trusted without a log line.

## Also observed this tick (not acted on)
INDEX still marks 10 rows RED, but for 9 of them the newest completed run on main now returns `success`
(alpha-engine-fast 52810655821, auto-shutdown-monitor 52710363872, db-sync-to-mirror 52699903657,
dna_strategy_pipeline 52792262961, ml-forward-test 52796866864, momentum-scanner 52794545711,
schema-drift-audit 52673085404, strategy-exploration 52748779246, torontoevent-spike-scanner 52830054653).
Those are run CONCLUSIONS from each workflow's own endpoint only - no log evidence was collected, so no verdict was
changed. INDEX is stale for 9 of 10 RED rows and needs a log-level re-verification pass.

## What was NOT done
- No code change, no PR, no merge.
- Did not lower the `--min-signals` threshold (explicitly "not recommended") and did not open an issue for the shortfall.
- Did not re-verify the 9 RED rows whose latest run is now green, beyond reading their conclusions.
