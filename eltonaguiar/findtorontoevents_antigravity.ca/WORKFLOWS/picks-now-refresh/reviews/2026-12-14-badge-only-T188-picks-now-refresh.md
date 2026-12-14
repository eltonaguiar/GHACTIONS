# badge-only T188 - `picks-now-refresh`

- run: [49362341686](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49362341686)
- event: schedule created `2026-12-14T18:36:57Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T18:44:42.4069347Z picks_now.json fresh: OK`
- supporting: `2026-12-14T18:44:42.4068471Z picks_now.json generated_at=2026-12-14T18:38:36 age=0.1h picks=28`
- supporting: `2026-12-14T18:44:42.1603272Z   ✅ Done — 329 symbols scored`
- supporting: `2026-12-14T18:56:16.4057427Z [main caf253e3] chore(picks-now): auto-refresh 2026-12-14 18:55 UTC [skip ci]`
- supporting: `2026-12-14T18:56:33.3304370Z Pushed successfully on attempt 2`
- supporting: `2026-12-14T18:56:35.4278142Z FTP deploy complete`
- note: Cron `27 6,12,18 * * *`, 573 runs. Screener scored 329 symbols -> picks_now.json n_scored=325, 28 picks, generated_at 18:38:36Z, freshness guard 'fresh: OK'; merge_model_picks added 3; DB save 'Saved 3 picks'; 17 resolutions applied. First push failed (attempt 1 'failed to push some refs'), attempt 2 succeeded — terminal line is the success. Warnings: `[WARN] DB save skipped (use GHA for production tracking): nan can not be used with MySQL`; model picks warning 88.7h old (>48h); OHLCV refresh 381 success / 288 failed; Binance 451 geo-block on all mirrors (crypto priced via fallback); 0/9 classes money-ready. FTP deployed 4 files (picks_now.json 151,556 B) with stale=False.
- run id resolved from this workflow's own `picks-now-refresh.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 14:30 EST
