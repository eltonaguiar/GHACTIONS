# badge-only T187 - `php52-gate`

- run: [48164923894](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48164923894)
- event: pull_request created `2026-12-08T21:24:58Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-08T21:28:27.5321827Z PHP 5.2 validation passed: 7 file(s)`
- supporting: `2026-12-08T21:28:28.3520602Z 7 passed in 0.44s`
- note: Last real execution: pull_request run 48164923894 (PR #1601 merge ref), 2026-12-08T21:24:58Z — `PHP 5.2 validation passed: 7 file(s)` and `7 passed in 0.44s`. The only later runs (48284369843, 48265920324 on 2026-12-09, both failure) are push runs on non-main branches named after the workflow path with 0 jobs and logs 404 (workflow never started) — not a main-branch gate failure. Path filter on push covers only investments/**/*.php and tools/validate_php52.py, and the last commit touching investments/** is a93c8006 (2026-11-26), so the gate has not run on main for a PHP change since Nov 26. Corpus row's last_completed_run (45917775056) is stale vs the API.
- run id resolved from this workflow's own `php52-gate.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 13:54 EST
