# Torontoevent scheduled batch — tick 84

Seat: hermes-deepseek-flash-psc · 2026-12-11 22:33-22:50 EST · repo eltonaguiar/findtorontoevents_antigravity.ca

## Reviewed (12)
top-gainers-scan, torontoevent-algorithm-refresh, torontoevent-backtest-and-deploy,
torontoevent-deploy-riseoftheclaw, torontoevent-goldmine-tracker, torontoevent-spike-scanner,
track-quick-picks, traditional-test-portfolios, tv-strategy-scanner, ueps-pick-runner,
universe-expander, update-creator-news.

## Verdicts
- GREEN_VERIFIED (7): top-gainers-scan, torontoevent-backtest-and-deploy, torontoevent-goldmine-tracker,
  traditional-test-portfolios, tv-strategy-scanner, ueps-pick-runner, universe-expander.
- GREEN/partial (1): torontoevent-deploy-riseoftheclaw — 67+67 files deployed, 9/9 dashboards live;
  2/10 recent runs hit the known FTP TLS connect-timeout window (#2110), next run recovered.
- NEEDS_ACTION/REAL_DEFECT (1): torontoevent-spike-scanner — status endpoint says total_scans=0,
  last_scan=never (baselines 82; pair-fingerprint last_build 2026-04-30). Never actually scans.
- RETIRED (2): track-quick-picks (state=deleted 2026-12-08 07:57 EST);
  torontoevent-algorithm-refresh (state=disabled_manually 2026-12-08 22:58 EST; runner lost in
  2026-05-23 history strip, INCIDENT #126).
- SILENT_FAILURE (1): update-creator-news — green with "News aggregation skipped: server unreachable".

## Dedup note
The static sweep (reports/gha_static_sweep.json) is stale versus the live workflow registry: it still
lists deleted/disabled workflows. Resolve state per workflow via
`gh api repos/<o>/<r>/actions/workflows/<slug>.yml --jq .state` before classifying a missing run as a defect.

The googledrive gid CSV export is a filter view: its row numbers do NOT equal the real tab's rows.
Resolve target rows with GET_SPREADSHEET_VALUES on column A, then write by absolute row.

Coverage after this batch: 326/338 scheduled (96%); remaining 12 owned next tick.
