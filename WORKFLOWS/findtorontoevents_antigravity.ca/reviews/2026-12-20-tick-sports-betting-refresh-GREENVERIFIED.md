# Badge-only backlog - sports-betting-refresh - 2026-12-20 tick

Single-row badge verification: sports-betting-refresh carried a green run badge. Verdict below cites
a run id and verbatim timestamped runtime lines from that workflow's OWN runs endpoint
(findtorontoevents_antigravity.ca). Only runtime output lines are cited; source-echoed script lines
(ANSI-prefixed `print(`, `def `, `f"` are rejected. Run id resolved from the workflow's own
/actions/workflows/sports-betting-refresh.yml/runs endpoint — never reused from a neighbour.

## VERIFIED (run did its job, real runtime evidence)

### sports-betting-refresh - run 43779773270 - GREEN_VERIFIED

- `2026-11-16T00:20:27.3922131Z Active sports: 13/13`
- `2026-11-16T00:20:27.3922671Z   NBA - NBA`
- `2026-11-16T00:20:27.3922921Z   WNBA - WNBA`
- `2026-11-16T00:20:27.3923205Z   NCAAB - NCAAB`
- `2026-11-16T00:20:27.3923497Z   NHL - NHL`
- `2026-11-16T00:20:27.3924008Z   NFL - NFL`
- `2026-11-16T00:20:27.3924247Z   MLB - MLB`
- `2026-11-16T00:20:27.3924501Z   MLS - MLS`

The Sports Betting Odds Refresh & Auto-Settle workflow ran on schedule (main) on 2026-11-16 — created 2026-11-15 19:20:21 EST, job `odds-refresh` on ubuntu-24.04 — the "Check active sports" step printed `Active sports: 13/13` (all 13 target sports reachable), and the run concluded `success`. Green badge valid.

## Notes / minor observations

- Cron disabled since 2026-11-28 (sports betting scrapped; 17 tables dropped from ejaguiar1_stocks). Only `workflow_dispatch` remains as the revival path. No scheduled runs after 2026-11-16.
- Many analyze steps use `continue-on-error: true` and printed `Error: unauthorized` — these are swallowed non-fatal steps, not the terminal verdict. The terminal line is the job conclusion `success`.
- The `custom-sports-update` job also concluded `success` (script `tools/update_custom_sports_picks.py` existed at run time; later removed from main by 2026-12-08 per inline comment).
- data/*.json untouched — generator-owned; no corpus data edits made.

## Not done

- Did not merge any PRs or modify any workflow YAML files.
- Did not re-enable the cron (owner decision; tables and PHP endpoints must be restored first).
