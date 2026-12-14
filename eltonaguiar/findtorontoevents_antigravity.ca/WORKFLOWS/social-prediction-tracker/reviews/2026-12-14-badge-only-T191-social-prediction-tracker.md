# badge-only T191 - `social-prediction-tracker`

- run: [49390842515](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49390842515)
- event: schedule created `2026-12-14T20:56:37Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T21:02:35.9518689Z 2026-12-14 21:02:35,951 [INFO] predictions.audit_push: Audit push complete: 11 recorded, 123 skipped from 7 platforms (run_id=29a0fec5-8db9-4779-b949-488b18b5abdf)`
- supporting: `2026-12-14T21:00:53.6135884Z StockTwits total: 168 predictions from 300 messages`
- supporting: `2026-12-14T21:02:35.9527166Z 2026-12-14 21:02:35,952 [INFO] predictions.audit_push: Result: {'status': 'ok', 'recorded': 11, 'skipped': 123, 'run_id': '29a0fec5-8db9-4779-b949-488b18b5abdf'}`
- note: GREEN_VERIFIED_WITH_WARNINGS. Cron `55 */2 * * *`, 2,455 runs. Real work: StockTwits 168 predictions from 300 messages, 4chan /biz/ 8, CoinCodex 3, Polymarket 2, YouTube KOL transcript 2; audit push recorded 11 new (123 duplicates skipped), 134 active validated. But a majority of the 21 scraper legs return 0: Reddit 403 blocked (all subreddits), TradingView 0 ideas, CoinMarketCap 0, Crypto Community 0, Substack 0, 4chan 10/11 threads 0, and Scrapling fails with `Unknown parser argument: "auto_match"` on Kalshi/Limitless/CoinCodex/Web KOL/Crypto Community.
- run id resolved from this workflow's own `social-prediction-tracker.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 16:11 EST
