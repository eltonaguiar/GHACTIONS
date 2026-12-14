# badge-only T184 - `ml-forward-test`

- run: [49291619389](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49291619389)
- event: schedule created `2026-12-14T12:58:18Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T13:02:15.6077974Z Found 0 model files`
- supporting: `2026-12-14T13:02:15.6091824Z ##[warning]Too few models (0). Skipping forward test.`
- note: Workflow name says 'ML Forward Test 1745 Models' but the precondition always sees 0 models: .gitignore:258 ignores ml_crypto_predictor/enhanced_models/models/*.joblib and nothing restores them; both work steps are gated on skip != 'true'. Same 'Found 0 model files' in 49249109320, 49215943644, 49189682147. live_picks/ is also gitignored (.gitignore:446/514). Issue #2304.
- run id resolved from this workflow's own `ml-forward-test.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 11:28 EST
