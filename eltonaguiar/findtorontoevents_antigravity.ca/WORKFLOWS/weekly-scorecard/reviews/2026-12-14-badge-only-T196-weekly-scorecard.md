# badge-only T196 - `weekly-scorecard`

- run: [49229558110](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49229558110)
- event: schedule created `2026-12-14T06:45:26Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T06:46:11.5208684Z Pushed successfully on attempt 1`
- supporting: `2026-12-14T06:46:02.3923616Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/reports/weekly_scorecard/scorecard.md`
- supporting: `2026-12-14T06:46:03.9274395Z [main c984eb90] chore(scorecard): weekly verdicts [skip ci]`
- supporting: `2026-12-14T06:46:03.5468715Z Artifact weekly-scorecard has been successfully uploaded! Final size is 2339 bytes. Artifact ID is 16724880415`
- supporting: `2026-12-14T06:46:02.3904426Z - provenance gate could not run: module 'provenance_resolver' has no attribute 'gate_problems'`
- issue: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2338
- note: GREEN_VERIFIED_WITH_WARNINGS — cron `17 6 * * 1`, 9 runs (4 schedule). Run 49229558110 (2026-12-14 06:45Z): scorecard generated and written (`wrote .../reports/weekly_scorecard/scorecard.md`), `--strict` exited 0, artifact 2,339 B uploaded (ID 16724880415), commit c984eb90 2 files 2+/2-, pushed on attempt 1. Scorecard content is honest: 9 verdict rows = 7 NOT RUN, Provenance ledger EMPTY (0 records), Provenance resolution NO DATA. WARNING → issue #2338: the `--strict` provenance sub-gate has never run — every successful run prints `- provenance gate could not run: module 'provenance_resolver' has no attribute 'gate_problems'` exactly as a note (not an alert), so the 2026-11-22 'one definition' refactor is half-landed; the separate hourly provenance-verify.yml still runs provenance_resolver.py --gate blocking. Two earlier push-trigger runs on 2026-12-09 failed on branches (48284852930, 48266186512), not main.
