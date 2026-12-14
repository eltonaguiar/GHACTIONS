# badge-only T160 - `ab_analysis`

- run: [49071401202](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49071401202)
- event: schedule created `2026-12-13T05:23:48Z`
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-12-13T05:25:30.7722915Z [main 22d7e771] chore: A/B analysis + zero-PnL audit refresh [skip ci]`
- stat: `2026-12-13T05:25:30.7723897Z  19 files changed, 179 insertions(+), 194 deletions(-)`
- run id resolved from this workflow's own `ab_analysis.yml` runs endpoint (`?branch=main`)
- Terminal: Real side effect: A/B + zero-PnL refresh committed and pushed to main; hub-vintage and source-reversion guards OK. The `# GATE: FAIL (need DSR>=0.85)` line is the CT-friction MC report's own measured verdict written into `cot_step7_friction_adjusted_mc.json`, not a job-level failure — that output file is produced and committed.
- reviewer: hermes-deepseek-flash 2026-12-13 19:35 EST
