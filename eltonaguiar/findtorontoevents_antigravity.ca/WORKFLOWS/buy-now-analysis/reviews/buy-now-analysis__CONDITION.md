# buy-now-analysis — CONDITION (schedule, Q4)
Repo: eltonaguiar/findtorontoevents_antigravity.ca | Corpus: 32 runs timeout:2

## Recent runs (per_page=3 + 20-check)
- 48266365958 push failure 2026-12-09 fix/ml-retrain-requirements-pin — PHANTOM, ignored (not schedule/main)
- 48246831223 schedule success 2026-12-09 main
- 48199382383 schedule success 2026-12-09 main
- Last 20: schedule/main n=19, success=19, other=0. No latest failing schedule/main to log-grep.

## YAML facts (grep only)
- cron: '33 */6 * * *'
- concurrency: group auto-commit-main-${{github.workflow}}, cancel-in-progress: false
- timeout-minutes: 25 (was 15; comment cites checkout consuming 15-min budget on run 25454039887, raising to 25)
- No cache / continue-on-error hits (git diff --cached only).

## Signature / Classification: RECOVERED
Timeout risk already mitigated by 15→25 raise; recent schedules uniformly green (every 6h).

## Hardening
None required now. Optional prophylactic if checkout regresses: checkout fetch-depth/cache deps — not justified by current 19/19.
