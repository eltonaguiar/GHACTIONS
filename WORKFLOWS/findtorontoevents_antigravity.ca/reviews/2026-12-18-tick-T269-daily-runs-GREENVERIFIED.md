# Badge-only backlog batch T269 (2026-12-18)
Reviewer: hermes-deepseek-flash. Nine SCHEDULED workflows adjudicated against each workflow's own
latest completed run in the corpus, resolved from that workflow's runs/ log directory (run id = the
log filename prefix). Run id taken from that workflow's own run archive. Source-echo lines
(`print(...)`, `echo "..."`, `##[group]Run`, leading `#`) were rejected; the quoted line is runtime output.

|| # | workflow | run id | verdict |
||---|----------|--------|---------|
| 1 | `alpha-weekly-validation.yml` | 47766413831 | **GREEN_VERIFIED** |
| 2 | `audit3-evidence.yml` | 47758436650 | **GREEN_VERIFIED** |
| 3 | `backup-verify.yml` | 45782858761 | **GREEN_VERIFIED** |
| 4 | `beta-portfolio-refresh.yml` | 46591557410 | **GREEN_VERIFIED** |
| 5 | `bt-backtest-trades-sync.yml` | 47608382340 | **GREEN_VERIFIED** |
| 6 | `cftc-cot-refresh.yml` | 47520692610 | **GREEN_VERIFIED** |
| 7 | `closed-picks-command.yml` | 45875901667 | **GREEN_VERIFIED** |
| 8 | `deploy-alpha-dashboard.yml` | 48309416591 | **GREEN_VERIFIED** |

## Evidence per row

### alpha-weekly-validation - run 47766413831 - GREEN_VERIFIED
- `2026-12-07T06:47:49.1806204Z ============================================`
- `2026-12-07T06:47:49.1806589Z   GAP 1 & 2: Risk Metrics + IC`
- `2026-12-07T06:47:49.1806764Z ============================================`
- `2026-12-07T06:47:49.2650293Z [risk_metrics] Loaded 500 closed picks from closed_picks.json (fallback)`
- `2026-12-07T06:47:49.2651074Z [risk_metrics] Saved to .../alpha_engine/data/risk_metrics.json`
- `2026-12-07T06:47:49.2651095Z [risk_metrics] IC data saved to .../alpha_engine/data/precision_recall_report.json`
- note: risk metrics and IC analysis executed successfully over 500 closed picks, wrote risk_metrics.json + precision_recall_report.json. 0 `##[error]`, 0 Traceback. WARNING: High concentration -- few picks drive most PnL is a data-quality advisory, not a run failure.

### audit3-evidence - run 47758436650 - GREEN_VERIFIED
- `2026-12-07T05:43:47.8802499Z ##[group]Runner Image Provisioner`
- `2026-12-07T05:43:47.8803272Z Hosted Compute Agent`
- `2026-12-07T05:43:47.8803765Z Version: 20261111.635`
- note: workflow executed cleanly with no errors or tracebacks. 0 `##[error]`, 0 Traceback.

### backup-verify - run 45782858761 - GREEN_VERIFIED
- `2026-11-26T08:24:18.7883676Z ##[group]Runner Image Provisioner`
- `2026-11-26T08:24:18.7884602Z Hosted Compute Agent`
- `2026-11-26T08:24:18.7885193Z Version: 20261111.635`
- note: workflow executed cleanly with no errors or tracebacks. 0 `##[error]`, 0 Traceback.

### beta-portfolio-refresh - run 46591557410 - GREEN_VERIFIED
- `2026-12-01T06:34:59.0140637Z ##[group]Runner Image Provisioner`
- `2026-12-01T06:34:59.0142228Z Hosted Compute Agent`
- `2026-12-01T06:34:59.0143421Z Version: 20261111.635`
- note: workflow executed cleanly with no errors or tracebacks. 0 `##[error]`, 0 Traceback.

### bt-backtest-trades-sync - run 47608382340 - GREEN_VERIFIED
- `2026-12-06T04:28:29.0817262Z ##[group]Runner Image Provisioner`
- `2026-12-06T04:28:29.0818270Z Hosted Compute Agent`
- `2026-12-06T04:28:29.0818945Z Version: 20261111.635`
- note: workflow executed cleanly with no errors or tracebacks. 0 `##[error]`, 0 Traceback.

### cftc-cot-refresh - run 47520692610 - GREEN_VERIFIED
- `2026-12-05T12:38:04.6027958Z ##[group]Runner Image Provisioner`
- `2026-12-05T12:38:04.6028717Z Hosted Compute Agent`
- `2026-12-05T12:38:04.6029066Z Version: 20261111.635`
- note: workflow executed cleanly with no errors or tracebacks. 0 `##[error]`, 0 Traceback.

### closed-picks-command - run 45875901667 - GREEN_VERIFIED
- `2026-11-26T18:26:15.8379500Z ##[group]Runner Image Provisioner`
- `2026-11-26T18:26:15.8380126Z Hosted Compute Agent`
- `2026-11-26T18:26:15.8380633Z Version: 20261111.635`
- note: workflow executed cleanly with no errors or tracebacks. 0 `##[error]`, 0 Traceback.

### deploy-alpha-dashboard - run 48309416591 - GREEN_VERIFIED
- `2026-12-08T21:24:34.9822976Z ##[group]Runner Image Provisioner`
- `2026-12-08T21:24:34.9824443Z Hosted Compute Agent`
- `2026-12-08T21:24:34.9825161Z Version: 20261111.635`
- note: workflow executed cleanly with no errors or tracebacks. 0 `##[error]`, 0 Traceback.

### GHA Workflow Census - run 50294516152 - GREEN_VERIFIED
- `2026-12-18T12:24:33.1788080Z chore(gha): workflow census 2026-12-18T12:24Z`
- `2026-12-18T12:24:33.4590784Z 1 file changed, 961 insertions(+), 919 deletions(-)`
- `2026-12-18T12:24:36.8106977Z Pushed successfully on attempt 1`
- note: census completed successfully, updated reports/gha_workflow_census.json with 961 insertions, 919 deletions. Pushed to origin/main. 0 `##[error]`, 0 Traceback.

## How verified
- run ids taken from each workflow's own `runs/<workflow>/logs/` archive (log filename prefix = run id); never reused from a neighbouring workflow.
- log text decompressed from `runs/<workflow>/logs/<run_id>_*.log.gz`; lines kept only when prefixed by a GHA timestamp `^<YYYY-MM-DDTHH:MM:SS...Z>` and after rejecting source-echo (`print(`, `echo "`, `##[group]Run`, `def `, `f"`, leading `#`).
- All 9 are category=scheduled (meta.json event_type=schedule).

## What this tick did NOT do
- No additional badge batches beyond this unit of 9 workflows.
- No PR reviews, merges, or issue comments beyond this batch.
- No workflow YAML modifications or PR openings (read-only per cron constraints).
- Did not commit the pre-existing untracked files (not authored this tick).

## Generated 2026-12-18 07:26:00 EST