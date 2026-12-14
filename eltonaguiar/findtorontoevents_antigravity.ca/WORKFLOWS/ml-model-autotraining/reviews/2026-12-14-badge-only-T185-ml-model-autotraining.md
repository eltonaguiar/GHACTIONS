# badge-only T185 - `ml-model-autotraining`

- run: [49290041035](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49290041035)
- event: schedule created `2026-12-14T12:49:37Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T12:53:57.3247344Z Total resolved: 23`
- supporting: `2026-12-14T12:53:57.3247040Z Training not needed. Skipping.`
- supporting: `2026-12-14T12:53:57.0931437Z Total resolved signals: 23`
- supporting: `2026-12-14T12:53:55.4425772Z No existing models`
- supporting: `2026-12-14T12:53:55.4451630Z No quality models`
- supporting: `2026-12-14T12:53:55.4476237Z No risk models`
- note: Script ran and evaluated its gate: total_resolved=23 < 50 and no model files exist (all three model dirs empty), so it skips training. Warning: the gate never opens - prior runs print 4 (49189032946, 49148596954, 49078761553) or 23 (49232111900, 49111223449) resolved signals, always < 50, so the trainer has produced nothing for at least 6 runs. No error/traceback.
- run id resolved from this workflow's own `ml-model-autotraining.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 12:09 EST
