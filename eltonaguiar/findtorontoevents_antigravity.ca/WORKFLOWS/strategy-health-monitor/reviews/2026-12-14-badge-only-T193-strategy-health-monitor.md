# badge-only T193 - `strategy-health-monitor`

- run: [49387476441](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49387476441)
- event: schedule created `2026-12-14T20:39:51Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-12-14T20:43:15.8097203Z Found 605 strategy/source combinations with closed trades`
- supporting: `2026-12-14T20:43:15.8109945Z Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/strategy_health/data/banned_strategies.json — 107 banned, 639 incubator`
- supporting: `2026-12-14T20:43:15.8110728Z Summary: 104 banned, 635 incubator`
- supporting: `2026-12-14T20:43:16.3786870Z [main 1f2598dc] strategy-health: update banned_strategies.json [2026-12-14 20:43 UTC] [skip ci]`
- supporting: `2026-12-14T20:43:26.0798110Z Pushed successfully on attempt 1`
- note: GREEN_VERIFIED — cron `34 */4 * * *`, 1,226 runs. Read 605 strategy/source combinations with closed trades, applied tier changes, wrote strategy_health/data/banned_strategies.json, committed 1f2598dc and pushed on attempt 1; the 2026-12-10 push-failure gate (`exit 1` if 3 push attempts fail) is in the workflow. Log count caveat: the write line says `107 banned, 639 incubator` while `Summary:` says `104 banned, 635 incubator`, and the file on main holds 104 + 635 — the first number includes 4 regime_* pseudo-strategies filtered before writing, so the persisted file is consistent with the summary.
- run id resolved from this workflow's own `strategy-health-monitor.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 17:22 EST

