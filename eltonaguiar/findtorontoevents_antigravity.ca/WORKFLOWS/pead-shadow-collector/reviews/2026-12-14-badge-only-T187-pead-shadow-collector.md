# badge-only T187 - `pead-shadow-collector`

- run: [48887676433](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48887676433)
- event: schedule created `2026-12-11T22:18:12Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-11T22:36:32.4997881Z [pead_shadow_runner] 2026-12-11T22:36:32.499520+00:00 — 0 PEAD shadow signal(s)`
- supporting: `2026-12-11T22:36:32.0417601Z {"ok": true, "ticker_count": 498, "completed": 498, "missing": 0, "cache_dir": "/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/data/earnings", "calendar_index": "/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/data/earnings/calendar.json"}`
- supporting: `2026-12-11T22:36:32.4999323Z [pead_shadow_runner] no new signals; log unchanged`
- supporting: `2026-12-11T22:36:33.2087875Z [main 16d74a96] chore(pead-shadow): collect H-002 shadow picks + earnings cache 2026-12-11T22:36Z [skip ci]`
- supporting: `2026-12-11T22:36:40.0257711Z Pushed successfully on attempt 1`
- note: Weekday cron '11 22 * * 1-5'. Earnings calendar refreshed 498/498 tickers; runner evaluated and produced 0 PEAD shadow signals (signal requires surprise>=5% and days_since_earnings<=3 per alpha_engine/equity_pead_strategy.py:37-39,193). pead_shadow_log.jsonl has 5 entries only, latest _runner_ts 2026-11-20T22:21:09Z (last commit bae3b2aa 2026-11-20) — a 16-weekday 0-signal streak; consistent with the post-Q3 earnings lull (no evidence of a fetch bug: calendar is complete), but worth rechecking after January earnings. Commit here is the earnings-cache update; pushed attempt 1.
- run id resolved from this workflow's own `pead-shadow-collector.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 13:54 EST
