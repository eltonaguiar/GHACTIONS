# rsi5070-forward-snapshot — CONDITION (schedule, Q4)
Repo: eltonaguiar/findtorontoevents_antigravity.ca | Corpus: 9 runs timeout:4

## Recent runs (per_page=3 + 20-check)
- 48266271471 push failure 2026-12-09 fix/ml-retrain-requirements-pin — PHANTOM, ignored (not schedule/main)
- 48254807528 schedule success 2026-12-09 main
- 48013153060 schedule success 2026-12-08 main
- Last 20: schedule/main n=17, success=17, other=0. No latest failing schedule/main to log-grep.

## YAML facts (grep only)
- cron: '40 7 * * *'
- concurrency: group rsi5070-forward-snapshot (separated from audit-dashboard dashboard-publish which parked/cancelled it), cancel-in-progress: false
- timeout-minutes: 25
- continue-on-error: true (L164, one step)
- No cache hits.

## Signature / Classification: RECOVERED
Prior queue-cancellation explicitly fixed by dedicated concurrency group; recent schedules uniformly green.

## Hardening
None required. Keep dedicated group + cancel-in-progress:false.
