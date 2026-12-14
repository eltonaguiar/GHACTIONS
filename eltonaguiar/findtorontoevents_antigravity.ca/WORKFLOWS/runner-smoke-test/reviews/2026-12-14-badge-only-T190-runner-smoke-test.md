# badge-only T190 - `runner-smoke-test`

- run: [48180267447](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48180267447)
- event: workflow_dispatch created `2026-12-08T22:48:23Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-08T22:49:32.0742734Z runner.name        = gx10-arm64-linux-2`
- supporting: `2026-12-08T22:49:33.8602749Z workflow files: 420`
- supporting: `2026-12-08T22:49:33.8693776Z tracked files:  53042`
- supporting: `2026-12-08T22:49:33.9448219Z repo size:      2.1G`
- supporting: `2026-12-08T22:50:03.9654893Z ##[warning]deliberate warning - proving warnings surface in the run log`
- supporting: `2026-12-08T22:50:03.9768128Z smoke test finished on gx10-arm64-linux-2 (Linux)`
- note: workflow_dispatch-only (0 crons), 33 runs total. Last green run 48180267447 (2026-12-08T22:48:23Z, the 4th of four identical dispatches) is a real probe on self-hosted gx10-arm64-linux-2 (20 cores, ARM64, checkout 53,042 files / 2.1G, deliberate warning surfaced). WARNING — badge is stale: the two newest runs are push-triggered FAILURES with zero jobs (48284589217 2026-12-09T10:46:32Z and 48266381104 2026-12-09T09:00:49Z; jobs total_count 0, logs 404). Both came from branch fix/forward-trackers-20261209 (now deleted) whose copy of runner-smoke-test.yml contained unresolved conflict markers (`<<<<<<< HEAD` around actions/checkout) — GitHub created a run with conclusion=failure and no jobs because the workflow could not be parsed. Not a main-branch defect; main's copy is clean and workflow_dispatch-only.
- run id resolved from this workflow's own `runner-smoke-test.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 15:40 EST
