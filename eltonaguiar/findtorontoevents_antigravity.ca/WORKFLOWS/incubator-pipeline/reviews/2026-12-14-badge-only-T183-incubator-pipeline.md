# badge-only T183 - `incubator-pipeline`

- run: [49233012674](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49233012674)
- event: schedule created `2026-12-14T07:10:43Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T07:16:00.6267717Z   Found 0 seed strategies`
- supporting: `2026-12-14T07:16:00.6267024Z [seed_extractor] WARNING: /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/alpha.db not found, returning empty`
- supporting: `2026-12-14T07:16:00.6301610Z   Seeds: 0 | Permutations: 4987 | Backtests: 24935`
- supporting: `2026-12-14T07:16:07.7997763Z Pushed successfully on attempt 1`
- supporting: `2026-12-14T07:16:09.5183611Z Deployed 3 files to findtorontoevents.ca`
- note: Output real (4679 candidates ranked, 35 saved, 20 paper-ready exported, commit 964d2476 pushed, 3 files deployed). STEP 1 is a permanent no-op in CI: the only source extract_seeds reads is alpha_engine/data/alpha.db, which .gitignore excludes (*.db, **/*.db); the docstring's MySQL audit-DB fallback has no code (seed_extractor.py:4 is the only mention of mysql). Issue #2302 filed. Row stays GREEN_VERIFIED in INDEX pending that issue.
- run id resolved from this workflow's own `incubator-pipeline.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 10:55 EST
