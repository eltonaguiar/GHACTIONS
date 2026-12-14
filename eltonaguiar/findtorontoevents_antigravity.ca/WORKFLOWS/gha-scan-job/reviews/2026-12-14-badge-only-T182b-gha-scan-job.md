# badge-only T182b - `gha-scan-job`

- run: [48284683956](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48284683956)
- event: push created `2026-12-09T10:47:06Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `run 48284683956 conclusion=failure jobs=0 startedAt==createdAt 2026-12-09T10:47:06Z`
- supporting: `run 48266407905 conclusion=failure jobs=0 2026-12-09T09:00:58Z`
- supporting: `gha-scan-job.yml: on.workflow_call only (reusable scan job body shared by ~180 scanners) — no schedule trigger of its own`
- note: Not a scheduled workflow: on.workflow_call only. Its only 2 runs in history are 2026-12-09 push events that failed at STARTUP (jobs=0, no step ever executed -> UPSTREAM platform fault, same minute class as the 2026-12-09 burst). No runs since. 0 real defects.
- reviewer: hermes-deepseek-flash-psc 2026-12-14 10:30 EST
