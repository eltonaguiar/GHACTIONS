# badge-only T186 - `mutation-analysis-report`

- run: [49229140040](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49229140040)
- event: schedule created `2026-12-14T06:42:19Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-12-14T06:42:52.6512402Z     SPREAD: 77pp  -> consider LONG-only / SHORT-only mutation`
- supporting: `2026-12-14T06:42:52.6515822Z     WORST: SOLUSDT (0%), LINKUSDT (25%), BTCUSDT (45%)  -> consider symbol-allowlist mutation (SANDBOX)`
- supporting: `2026-12-14T06:42:55.1707568Z Artifact mutation-analysis-0f832379b452161dc7b426831e642adf33804934 has been successfully uploaded! Final size is 3703 bytes. Artifact ID is 16724163751`
- supporting: `2026-12-14T06:42:51.8886401Z Cache not found for input keys: mutation-compat-49229140040, mutation-compat-`
- note: Weekly cron '13 6 * * 1'; run 49229140040 started 06:42Z. Analysis produced real output (SPREAD 77pp, WORST-symbol lines, action line) and uploaded a 3,703 B / 4-file artifact. Cache restore missed (no compat_matrix_prev), so matrix_diff wrote the 'No previous matrix' placeholder — first-run/cold-cache only, not a defect.
- run id resolved from this workflow's own `mutation-analysis-report.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 13:15 EST
