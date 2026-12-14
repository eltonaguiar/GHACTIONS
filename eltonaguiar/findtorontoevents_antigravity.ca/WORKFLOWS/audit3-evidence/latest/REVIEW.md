# audit3-evidence — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 47758436650 (schedule, 2026-12-07T05:43:44Z, attempt 1)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T02:50Z

## Cited log lines

```
2026-12-07T05:44:25.0064763Z wrote audit_dashboard/data/audit3_evidence.json: 3856 records, 240 strategies, 58 class mismatches, db=up
2026-12-07T05:44:25.0467350Z db: {"connected": true, "tables": {"bt_backtest_runs": {"rows": 1411, "columns_seen": 15}, "at_large_backtest_results": {"rows": 1105, "columns_seen": 21}, "at_incubator_backtest_results": {"rows": 1285, "columns_seen": 20}}, "records": 3801}
2026-12-07T05:44:29.9969762Z uploaded audit_dashboard/data/audit3_evidence.json -> /findtorontoevents.ca/audit3/audit3_evidence.json
```

## What this establishes

Registry built against a live DB (db=up: 3856 records, 240 strategies, 55 repo JSONs plus 3 MySQL tables totalling 3801 rows), committed as c40937ee and deployed by FTP to /findtorontoevents.ca/audit3/audit3_evidence.json.

## Caveat

Weekly cron '41 5 * * 1' (Mondays 05:41Z), so 2026-12-07 is the current scheduled run and the next is due 2026-12-14T05:41Z — six days without a run is the cadence, not a gap. The two newer red runs in its run list (48284277758, 48265941756) are push events on branches fix/forward-trackers-20261209 and fix/ml-retrain-requirements-pin; they are not schedule evidence and are out of scope. The registry reports 58 class mismatches of its own.

## Method

Run id resolved from this workflow's own runs endpoint (`branch=main`) — never reused from a neighbouring workflow. Every cited line above was extracted verbatim from that run's own log and re-checked as an exact substring of it; executor echoes (`[command]`, step `with:` blocks, YAML bodies) were excluded, so no line here is source code printed into the log.
