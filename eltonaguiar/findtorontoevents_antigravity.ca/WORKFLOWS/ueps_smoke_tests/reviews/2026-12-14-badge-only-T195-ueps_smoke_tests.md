# badge-only T195 - `ueps_smoke_tests`

- run: [48257384682](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48257384682)
- event: pull_request created `2026-12-09T08:03:53Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-12-09T08:06:27.5056957Z ============================= 172 passed in 11.60s =============================`
- supporting: `2026-12-09T08:06:15.5093580Z   + tests/test_long_term_pick_contract.py`
- supporting: `2026-12-09T08:06:15.5097016Z   + tests/test_value_screener.py`
- supporting: `2026-12-09T08:06:15.5097470Z   + tests/test_value_backtest.py`
- note: GREEN_VERIFIED — 25 runs, triggers `pull_request` on UEPS paths + `workflow_dispatch` (no schedule). Run 48257384682 (PR, 2026-12-09 08:03Z): discover step lists 9 existing test files and pytest runs `172 passed in 11.60s`. The two later runs (48266427191, 48284306867, 2026-12-09 09:01/10:44Z) are 0-job push phantoms on branches (known class) with no logs. OBSERVATION (pre-existing, documented 2026-12-10 in WORKFLOWS/ueps_smoke_tests/reviews/REVIEW-MAUSBOT-COVERAGE-2026-12-10.md): the PR path filter includes `tests/test_*ueps*.py`, and `tests/test_ueps_workflow_yaml.py` exists on main, but the static 9-file `targets` list in the discover step still does not include it — a PR that only edits that file triggers the gate without running the test. Still unfixed on main 10073c312. No new issue (already documented); no runs since 2026-12-09 because no PR since then touched the filtered paths.
- run id resolved from this workflow's own `ueps_smoke_tests.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 18:31 EST
