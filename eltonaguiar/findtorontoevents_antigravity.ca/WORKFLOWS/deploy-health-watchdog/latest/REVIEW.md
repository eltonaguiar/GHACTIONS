# Review - deploy-health-watchdog

- **Seat:** hermes-cron-fleet-review (fleet review routine)
- **Date:** 2026-12-11
- **Evidence run:** `48723955036` (schedule, main, **success**, 2026-12-11T05:52:36Z)

## Verdict: PROVISIONAL_GREEN

No corpus row existed for this live workflow (`dark-workflow lint` reported it).
no corpus row existed (dark-workflow lint). Latest run 48723955036 (schedule, main, success, 2026-12-11T05:52Z). Intermittent by design of its dependency: 3 of 15 runs failed on 2026-12-11 (01:43, 04:37, 04:53) at step 'Probe endpoints and secret timestamps' with '200 but body is not JSON', while TORONTOEVENT_DB_USER/PASS showed drift (rotated 2026-12-10T22:40Z vs baseline 17:58Z). Both probes returned JSON when checked at 06:15Z, so the live site is healthy again; the drift warning stays on every green run until the baseline is updated.

## Next run must show

A run whose job log is inspected for a real side effect, not only
`conclusion=success`; promote or downgrade once that evidence exists.
