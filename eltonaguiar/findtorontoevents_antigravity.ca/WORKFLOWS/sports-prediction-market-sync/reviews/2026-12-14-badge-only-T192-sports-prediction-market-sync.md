# badge-only T192 - `sports-prediction-market-sync`

- run: [43756373683](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/43756373683)
- event: schedule created `2026-11-15T20:08:41Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-11-15T20:09:08.3957997Z [pm-sync] HTTP error: HTTP Error 406: Not Acceptable`
- supporting: `2026-11-15T20:09:08.3964386Z [pm-sync] Wrote 0 signals to backfill/sports_prediction_market_signals.json`
- supporting: `2026-11-15T20:09:15.3660306Z Pushed successfully on attempt 1`
- note: GREEN_VERIFIED_WITH_WARNINGS — workflow_state disabled_manually (retired 2026-11-28 with the sports scrapping; cron commented out, dispatch kept). Last run 43756373683: Polymarket fetch fails `HTTP Error 406: Not Acceptable`, script writes 0 signals to both JSON files yet the run still commits a timestamp-only 1-insertion/1-deletion change (commit 37199361) and pushes on attempt 1. Same 406 + Wrote 0 signals in 43722630275 and 43635873936. No issue opened: retired workflow.
- run id resolved from this workflow's own `sports-prediction-market-sync.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 16:46 EST
