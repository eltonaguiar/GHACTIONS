# badge-only T192 - `sports-betting-refresh`

- run: [43779773270](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/43779773270)
- event: schedule created `2026-11-16T00:20:21Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-11-16T00:20:27.7157314Z Error: unauthorized`
- supporting: `2026-11-16T00:20:27.5109670Z Error: missing THE_ODDS_API_KEY and ODDS_API_IO_KEY`
- supporting: `2026-11-16T00:20:47.8590856Z Working tree clean. Nothing to commit.`
- note: GREEN_VERIFIED_WITH_WARNINGS — workflow_state disabled_manually (retired 2026-11-28 with the sports scrapping, see updates/2026-11-28-empty-category-cleared-and-sports-db-scrapped.md; cron commented out, workflow_dispatch kept as revival path), so a green badge cannot fail. Last-run evidence (3/3 recent runs 43744858056, 43761633931, 43779773270) shows the odds-refresh job never worked: `Error: missing THE_ODDS_API_KEY and ODDS_API_IO_KEY` and `Error: unauthorized` 15x from the sports_picks.php analyze/daily_picks/settle calls, each masked by `|| true`. custom-sports-update skipped a missing tools/update_custom_sports_picks.py and committed nothing. No issue opened: retired workflow; revival needs the key + endpoint checks fixed first.
- run id resolved from this workflow's own `sports-betting-refresh.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 16:46 EST
