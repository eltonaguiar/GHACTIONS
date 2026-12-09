# ml-gatekeeper-train-ab — CONDITION (schedule, Q4)
Repo: eltonaguiar/findtorontoevents_antigravity.ca | Corpus: 8 runs timeout:12 rate_limited:4 (if=10 skip-risk, 4 logs noted)

## Recent runs (per_page=3 + 20-check)
- 48266017370 push failure 2026-12-09 fix/ml-retrain-requirements-pin — PHANTOM, ignored per brief (not schedule/main)
- 48145297760 schedule success 2026-12-08 main
- 47903260923 schedule success 2026-12-07 main
- Last 20: schedule/main n=16, success=16, failure=0, cancelled=0. No latest failing schedule/main run to log-grep.

## YAML facts (grep only)
- cron: '41 19 * * *' (L29)
- concurrency: group ${{github.workflow}}-${{github.ref}}, cancel-in-progress: false
- timeout-minutes: 60 (comment: prev 30 hit timeout during commit git-fetch-unshallow)
- No cache / continue-on-error hits in grep. Matrix-gating `if:` (dispatch-only arm select) is intentional, not skip-risk now passing.

## Signature / Classification: RECOVERED
Timeouts are historic; timeout already raised 30→60 and recent schedules uniformly green. No log signature available (no failing schedule/main).

## Hardening
None required. Keep timeout 60 + cancel-in-progress:false. Optional later: add cache only if fetch is proven hot path — not justified by current green runs.
