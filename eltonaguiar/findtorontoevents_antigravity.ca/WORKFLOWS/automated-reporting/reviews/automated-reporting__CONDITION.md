# automated-reporting — CONDITION (schedule, Q4)
Repo: eltonaguiar/findtorontoevents_antigravity.ca | Corpus: 11 runs timeout:6 (PROVISIONAL_GREEN noted)

## Recent runs (fetched this session before quota stop; per_page=3 + 20-check)
- 48265943562 push failure 2026-12-09 fix/ml-retrain-requirements-pin — PHANTOM, ignored (not schedule/main)
- 48264086790 schedule success 2026-12-09 main
- 48168590856 workflow_dispatch success 2026-12-08 fix/gha-scheduled-failures-20261208 (not schedule, for context)
- Last 20: schedule/main n=16, success=16, other=0. No latest failing schedule/main to log-grep.

## YAML facts (local grep only)
- cron: '40 8 * * *' and '40 9 * * 1' (weekly variant)
- concurrency: group ${{github.workflow}}-${{github.ref}}, cancel-in-progress: false
- timeout-minutes: 30 (generate-report job; schedule-fields reusable)
- No cache / continue-on-error hits (git diff --cached at commit step only).

## Signature / Classification: RECOVERED
Matches corpus PROVISIONAL_GREEN: timeouts historic, recent schedule/main uniformly green.

## Hardening
None required. Keep timeout 30 + cancel-in-progress:false.
