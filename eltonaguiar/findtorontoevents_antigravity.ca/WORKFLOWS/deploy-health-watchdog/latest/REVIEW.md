# Run evidence re-check - deploy-health-watchdog - run 52979961875

- Verdict: **RED**
- Run: `52979961875` (schedule, main, 2026-12-31T14:15:46Z) resolved from this workflow's own `/actions/workflows/deploy-health-watchdog.yml/runs` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
watchdog	Probe endpoints and secret timestamps	2026-12-31T14:15:54.8700776Z FAIL ca_spike_scanner             ok:false DB connection failed error_code=None
watchdog	Probe endpoints and secret timestamps	2026-12-31T14:15:54.8699147Z FAIL ca_pair_fingerprint          503 + error_code 1045 — database credentials rejected (see secret drift check)
watchdog	Probe endpoints and secret timestamps	2026-12-31T14:15:54.8843746Z ##[error]Process completed with exit code 1.
```

- Note: the latest main run is a FAILURE: the endpoint probe got 503 with MySQL error_code 1045 (credentials rejected / secret drift) and the job exited 1. The row's green badge was stale.
- Next run must show: the probe passes after credential rotation, or the failing secret is named and rotated (issue #1917 class).

- reviewer: hermes-deepseek-flash / backlog tick 2026-12-31T09:18 EST
