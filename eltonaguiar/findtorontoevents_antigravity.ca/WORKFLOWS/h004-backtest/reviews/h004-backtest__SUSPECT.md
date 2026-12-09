# h004-backtest.yml — SUSPECT review stub

Repo: eltonaguiar/findtorontoevents_antigravity.ca
Verified: 2026-12-09 (runs per_page=3)

## Runs (latest 3)
- 48266337596 push failure 2026-12-09T09:00:35Z fix/ml-retrain-requirements-pin
- 47764827921 schedule success 2026-12-07T06:34:24Z main
- 46367404403 schedule success 2026-11-30T06:35:21Z main

## Prior failure
- None on main schedule. Only failure = push phantom on fix/ml-retrain-requirements-pin (see 48266337596 above).

## YAML facts (grep)
- cron: "9 6 * * 1" (line 7, Mon 06:09 UTC)
- concurrency.group: ${{ github.workflow }}-${{ github.ref }} (lines 19-20)
- timeout-minutes: 30 (line 33)
- cache: pip (line 48); refresh_cache input gates --refresh-cache (lines 14, 64-65)

## Root cause / disposition
No scheduled failure on main; two consecutive weekly schedules succeeded. Push failure on feature branch is not a mainline health signal.
Disposition: KEEP as-is. No change warranted.
