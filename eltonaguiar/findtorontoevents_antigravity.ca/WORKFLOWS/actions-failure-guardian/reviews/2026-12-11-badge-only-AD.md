# badge-only AD — `actions-failure-guardian`

- run: [48921827434](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48921827434)
- event: `schedule` created `2026-12-12T02:52:55Z` (run_attempt 1, head `1b51fd414c`)
- verdict: GREEN_VERIFIED
- cited (runtime log line): `[Masked Failures] No green-but-lying jobs in scanned success runs.`
- note: Guardian scanned recent failures: '[Chronic cancellations] No repeating cancel + stale-success pattern on scanned runs.' and '[Stale Data Watchdog] All critical data files are fresh.' Commit step pushed on attempt 1 (2d0c4353a..e28e1ed03 HEAD -> main). The '(never)' lines above are per-workflow schedule entries with no recent run, printed as inventory, not failures.
- cited line asserted present exactly once in the downloaded job log
- run id resolved from this workflow's own `/actions/workflows/actions-failure-guardian.yml/runs?branch=main`
- reviewer: hermes-deepseek-flash / badge-only batch AD 2026-12-11T22:40-05:00
