# badge-only T194 - `swarm-pick-review`

- run: [49208567700](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49208567700)
- event: schedule created `2026-12-14T03:54:40Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T03:56:24.5619118Z No picks in store.`
- supporting: `2026-12-14T03:56:24.5196813Z [promote_tournament] No recent tournament submissions found (last 3d). Nothing to promote.`
- supporting: `2026-12-14T03:56:24.6012119Z No picks in store.`
- supporting: `2026-12-14T03:56:24.7162208Z OK: 0 picks pass schema`
- supporting: `2026-12-14T03:56:24.7800934Z [ai-leaderboard] 43 engine(s), 301/340 resolved picks -> /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/ai_leaderboard/ai_leaderboard_index.json`
- supporting: `2026-12-14T03:56:38.9923640Z  1 file changed, 1 insertion(+), 1 deletion(-)`
- supporting: `2026-12-14T03:56:41.5446093Z Pushed successfully on attempt 1`
- issue: #2329
- note: SILENT_FAILURE — issue #2329. 202 runs, cron `48 3 * * *`. `No picks in store.` is printed 4x per run (outcome_resolver_swarm, weekly_review --days 7, weekly_review --all, pattern_miner); `OK: 0 picks pass schema`; the only content change committed is 1 line in audit_dashboard/data/ai_leaderboard/ai_leaderboard_index.json. Identical in 49063785755 (2026-12-13) and 48927464431 (2026-12-12). Root cause (measured): (1) the store the workflow reads, `audit_dashboard/data/swarm_picks.json` (STORE_PATH in tools/swarm/outcome_resolver_swarm.py), does not exist on main — only `audit_dashboard/data/swarm_picks_OLD.json` and `gh-pages/audit_dashboard/data/swarm_picks.json` — and swarm_pick_schema.load_store() returns [] when the path is missing; no step creates it. (2) tools/swarm/promote_tournament_picks.py reads data/ai_tournament/submissions/*.json with MAX_AGE_DAYS=3, but the 283 submissions on main end at 2026-06-04, so the promoter prints `No recent tournament submissions found (last 3d). Nothing to promote.` every night.
- run id resolved from this workflow's own `swarm-pick-review.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 17:56 EST
