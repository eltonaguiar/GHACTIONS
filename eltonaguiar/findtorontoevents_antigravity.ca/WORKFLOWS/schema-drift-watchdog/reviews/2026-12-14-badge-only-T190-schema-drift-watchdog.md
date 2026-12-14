# badge-only T190 - `schema-drift-watchdog`

- run: [49259233920](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49259233920)
- event: schedule created `2026-12-14T09:54:45Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T09:55:19.5965704Z Added: 18 | Removed: 0 | Type-changed: 0`
- supporting: `2026-12-14T09:55:19.5965332Z Using baseline: schemas/baseline_2026-05-31.json`
- supporting: `2026-12-14T09:55:19.5980736Z ##[warning]SCHEMA_DRIFT_ADDED at_raw_picks.reverse_split_affected (type=tinyint)`
- supporting: `2026-12-14T09:55:19.6008873Z OK: no breaking schema drift`
- note: Cron `50 9 * * *`, 220 runs total, 27/30 last success. Connects to mysql.50webs.com as ejaguiar1_stocks with DB_STOCKS_PASSWORD (accepted), diffs against schemas/baseline_2026-05-31.json: Added 18 columns (all emitted as ::warning), Removed 0, Type-changed 0, verdict 'OK: no breaking schema drift'. Warn-worthy: the baseline is 6.5 months old so 18 column additions are permanently tolerated as warnings; consider refreshing the baseline.
- run id resolved from this workflow's own `schema-drift-watchdog.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 15:40 EST
