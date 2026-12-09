# etf-forward-tracker.yml — SUSPECT review stub

Repo: eltonaguiar/findtorontoevents_antigravity.ca
Verified: 2026-12-09 (runs per_page=3)

## Runs (latest 3)
- 48266171441 push failure 2026-12-09T08:59:37Z fix/ml-retrain-requirements-pin
- 48238645740 schedule success 2026-12-09T05:47:04Z main
- 48181347764 workflow_dispatch success 2026-12-08T22:54:43Z fix/forward-tracker-commit-hang-20261208

## Prior failure
- 47996598990 schedule failure 2026-12-08T05:44Z main (exit 1)

> `[REGRESSION-FAIL] ET-05: replay n=407 vs hub n=406; replay end=2026-12-07 vs hub end=2026-11-30. Refusing forward emit.`

## YAML facts (grep)
- cron: "43 5 * * *" (line 21, daily 05:43 UTC)
- concurrency.group: etf-forward-tracker (lines 32-33)
- timeout-minutes: 25 (line 39)
- cache: none matched

## Root cause / disposition
Gate working-as-designed: regression gate correctly refused emit on hub/replay drift. Drift is in data (hub lagging replay by 1 row / 7 days), not workflow logic. Schedule recovered 2026-12-09 (48238645740 success).
Disposition: KEEP workflow; investigate hub data refresh upstream. Do not weaken gate.
