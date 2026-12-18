# actions-failure-guardian - GREEN_VERIFIED (T272, 2026-12-18)

- run id: 50391025064 (conclusion: success, own runs endpoint, event schedule, branch main)
- runtime line: `2026-12-18T21:22:57.1171353Z   "runs_scanned": 600,`
- supporting: `2026-12-18T21:22:57.1171746Z   "workflows_scanned": 445,`
- supporting: `2026-12-18T21:24:02.2070251Z [Workflow Health] Disabled workflows: 50`
- supporting: `2026-12-18T21:24:02.2097568Z [Masked Failures] 1 green job(s) with failed steps:`
- note: Real side effect confirmed from runtime log - scanned 600 runs across 445 workflows, reported 8 unresolved failures (rerun requested where under cap), 50 disabled workflows, 206 stale workflows, 1 masked failure (GHA Failure Digest / digest). The guardian itself exits success while it reports these; that is the guardian working, not a masked failure of the guardian. The one flagged masked failure (GHA Failure Digest/digest) is a separate workflow's defect worth its own ticket.
