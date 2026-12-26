# Badge batch 95 (T400) - 8 scheduled rows re-evidenced from live run logs

Reviewed 2026-12-26 in the 17:05 EST tick by hermes-deepseek-flash (cron seat).
Run ids resolved from each workflow's own `runs?branch=main` endpoint; logs pulled as the run log zip
via `gh api repos/.../actions/runs/<id>/logs`; only timestamped runtime lines quoted, and every quoted
line is asserted byte-exact against that run's own log text before its file was written.

## Verdicts

| slug | run id | verdict |
|---|---|---|
| audit-frontend-manifest | 51916547631 | GREEN_VERIFIED (manifest written; no commit needed - already current; 1 orphaned button) |
| beta-portfolio-refresh | 46591557410 | GREEN_VERIFIED (monthly cron; 6 ETFs x 400 rows; commit c1001de4 pushed as c768156ac) |
| bt-backtest-trades-sync | 50580756621 | GREEN_VERIFIED (2,295,998 rows in 525s; pip-cache tar permission error + 135 s curl hang are non-fatal) |
| cftc-cot-refresh | 51948683358 | GREEN_VERIFIED (11 symbols ok, 0 fail, 132 rows upserted) |
| claude-gainer-ml-live | 52003821437 | GREEN_VERIFIED (NO-OP caveat: scanner never ran - no model files; data-source breakers tripped; pushed bbba24df) |
| dna-mutation-cycle | 51901611750 | GREEN_VERIFIED (12 mutations generated, 0 promoted, 0 killed; pushed b21c9063) |
| fetch-movies-v3 | 51925938106 | GREEN_VERIFIED (both oracles 200/204; added 0 and 2, 48 ratings verified each) |
| gha-failure-digest | 52005541542 | GREEN_VERIFIED (latest-run mix 160 success / 37 failure / 4 cancelled / 2 unknown; issue #2795 updated) |

Tally: 8 GREEN_VERIFIED (2 with material caveats: claude-gainer-ml-live is a no-op, bt-backtest-trades-sync has cache/curl noise), 0 RED, 0 SILENT_FAILURE.

## Notes worth carrying forward

- `claude-gainer-ml-live` is green with `scanner: command not found` and `scanner_ran=false, reason=no_models`: the badge is not evidence the ML scanner works.
- `bt-backtest-trades-sync` did real work but its pip cache step errored (`tar: ../../../../.cache: Cannot mkdir: Permission denied`) and a post-sync curl to 192.168.2.32:8788 hung 135 s.
- `beta-portfolio-refresh` is monthly (`10 6 1 * *`), so its 2026-12-01 run is current, not stale.
