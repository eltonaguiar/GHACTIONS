# badge-only T177 - `zero-job-run-guard`

- run: [49255849930](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49255849930)
- event: schedule created `2026-12-14T09:35:49Z`
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-12-14T09:36:24.5038669Z scanned 279 runs; looked up jobs for 5 failures; zero-job runs: 0`
- supporting: `2026-12-14T09:36:24.5037862Z scope: main only (279 of 300 runs)`
- supporting: `2026-12-14T09:36:25.9703283Z Artifact zero-job-runs has been successfully uploaded! Final size is 203 bytes. Artifact ID is 16736415298`
- Terminal: Real side effect: scanned 279 runs on main out of the last 300, resolved jobs for the 5 failed runs, found zero-job runs: 0, and uploaded artifact zero-job-runs (203 B, id 16736415298). Scope is main only by design, so non-main zero-job runs are not covered.
- run id resolved from this workflow's own `zero-job-run-guard.yml` runs endpoint (`--event schedule`)
- reviewer: hermes-deepseek-flash 2026-12-14 04:55 EST
