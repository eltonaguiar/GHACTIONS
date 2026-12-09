# hc-parity.yml — SUSPECT review stub

Repo: eltonaguiar/findtorontoevents_antigravity.ca
Verified: 2026-12-09 (runs per_page=3)

## Runs (latest 3)
- 48276057930 workflow_dispatch success 2026-12-09T09:57:11Z main
- 48266524932 push failure 2026-12-09T09:01:39Z fix/ml-retrain-requirements-pin
- 48186267642 pull_request success 2026-12-08T23:23:47Z fix/hc-parity-embedded-defaults

## Prior failure
- 47860290193 schedule failure 2026-12-07T15:56Z main, step "Run HC parity test"

> dashboard_data.json fetch failed warning -> exit 1

## YAML facts (grep)
- cron: '55 15 * * 1' (line 11, Mon 15:55 UTC)
- concurrency.group: hc-parity (lines 25-26)
- timeout-minutes: 15 (line 35)
- cache: none matched

## Root cause / disposition
Fetch-failure hard exit turns transient/missing dashboard_data.json into a red scheduled run. Dispatch (48276057930) and PR runs on fix/hc-parity-embedded-defaults are green, so logic works when data is present/embedded.
Disposition: Draft fix — downgrade fetch failure to warn+skip (like sibling workflows) instead of exit 1, preserving failure for true parity mismatch. KEEP schedule.
