# badge-only AE — `copy-trader-intelligence`

- run: [48922271771](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48922271771)
- event: `schedule` created `2026-12-12T02:57:33Z` (run_attempt 1, head `cb26dae064`)
- verdict: GREEN_VERIFIED_WITH_RETRY
- cited (runtime log line): `Pushed dc4ff8b27 on index-only attempt 3`
- note: Pipeline produced data: 111 high-score picks, 100 clone picks, 534 patterns (434 theirs + 100 clones), 28 variations, 50 picks merged into the alpha-engine single-owner store; freshness watchdog refreshed=9 missing=0 stale=0. Degradations: every OKX mirror failed for both subpositions endpoints (all tracked OKX traders show 0 open positions), and the index-only push lost the race twice before succeeding on attempt 3/8. Technical analyzer OK on attempt 1.
- cited line asserted present exactly once in the downloaded job log (`count == 1`)
- run id resolved from this workflow's own `/actions/workflows/copy-trader-intelligence.yml/runs?branch=main`
- reviewer: hermes-deepseek-flash / badge-only batch AE 2026-12-12T04:00-05:00
