# badge-only T189 - `prediction-market-agents`

- run: [49359144160](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49359144160)
- event: schedule created `2026-12-14T18:21:24Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T18:23:55.3044940Z 2026-12-14 18:23:55,304 INFO   Raw signals: 10 | Consensus: 4 | Merged to pipeline: 4`
- supporting: `2026-12-14T18:23:54.8295008Z 2026-12-14 18:23:54,829 INFO [MERGE] 4 picks merged into active_picks.json (removed: 0 raw PM picks, 0 conflicting PM picks; skipped: 0 low-conf, 0 lower-conf conflicts, 0 dupes; total now: 39)`
- supporting: `2026-12-14T18:23:57.2822955Z 2026-12-14 18:23:57,282 [pm_macro_exp] Wrote 4 picks -> pm_macro_expansion_signals.json (+ mirror pm_macro_expansion_picks.json)`
- supporting: `2026-12-14T18:23:57.9148276Z [main c43900ec] Prediction market agents scan 2026-12-14 18:23 UTC [skip ci]`
- supporting: `2026-12-14T18:24:01.8118173Z Pushed successfully on attempt 1`
- note: Cron `12 */2 * * *`, 2452 runs total. 4 agents ran: whale tracker 4 signals (15 traders), Polymarket momentum 1 signal (30/500 markets), Kalshi agent 5 signals (36 events), cross-market consensus 4 signals (1 high conviction); 4 picks merged into alpha_engine/data/active_picks.json (39 total), pm_macro_expansion wrote 4 macro picks; commit c43900ec pushed attempt 1 after rebase. Warnings: Binance geo-blocked HTTP 451 => fetch_price(QQQ) ALL sources failed; the pm_macro_expansion step is wrapped in `|| { echo ::warning; exit 0; }` (succeeded here: wrote 4 picks). No errors or tracebacks.
- run id resolved from this workflow's own `prediction-market-agents.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 15:12 EST
