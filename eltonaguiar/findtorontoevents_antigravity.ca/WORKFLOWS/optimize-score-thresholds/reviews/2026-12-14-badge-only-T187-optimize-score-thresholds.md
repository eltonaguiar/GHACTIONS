# badge-only T187 - `optimize-score-thresholds`

- run: [49204800863](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49204800863)
- event: schedule created `2026-12-14T03:21:48Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-12-14T03:22:22.7025299Z Dashboard data found: 3500 closed picks`
- supporting: `2026-12-14T03:22:23.7293070Z Loaded 3500 closed picks`
- supporting: `2026-12-14T03:22:23.7302813Z Wrote thresholds to data/score_thresholds.json`
- supporting: `2026-12-14T03:22:24.9291254Z [main f7ce5537] auto: update context rankings and score thresholds [skip ci]`
- note: Daily cron '3 3 * * *' (comment says 03:30 UTC, cosmetic mismatch). Fetched dashboard_data.json from production (3500 closed picks), loaded 3500 for dynamic_threshold, wrote context_rankings.json / walkforward_results.json / score_thresholds.json (e.g. ALL: threshold=70, PF=9.26, WR=87.7%, n=20), committed [main f7ce5537] and pushed. Empty buckets in output: BOND n=0, FUTURES n=0 (PF 0.00) — data gap, not a run failure.
- run id resolved from this workflow's own `optimize-score-thresholds.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 13:54 EST
