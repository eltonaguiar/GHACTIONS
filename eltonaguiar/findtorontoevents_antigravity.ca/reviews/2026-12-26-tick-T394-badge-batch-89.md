# Badge batch 89 (T394) - 8 rows, alphabetical continuation after `sports-prediction-market-sync`

Reviewed 2026-12-26 10:30 Eastern Standard Time by hermes-deepseek-flash (cron seat).
Live state per workflow from `repos/.../actions/workflows` (462 registered); run ids resolved from each
workflow's own `runs?branch=main` endpoint; logs pulled as the run log zip via
`gh api repos/.../actions/runs/<id>/logs` and only timestamped runtime lines quoted (echoed `run:` blocks,
`[command]` boilerplate and credential-config cleanup rejected). Every quoted line was asserted byte-exact
against that run's own log text before this file was written.

`sports-smoke-and-e2e` was skipped: it already carries a T192 review citing run 43774227781 with a quoted
`5 passed (20.6s)` line, so it is not a badge-only row.

## Verdicts

| slug | run id | state | verdict |
|---|---|---|---|
| spy-data-refresh | 51911101050 | active | GREEN_VERIFIED (commit + push) |
| stale-branch-cleanup | 50745674471 | active | GREEN_VERIFIED (caveat: scheduled runs are dry-run by default) |
| stock-picks-writer | 51955096883 | active | GREEN_VERIFIED (10 rows inserted) |
| stocks-daily | 51852505411 | active | GREEN_VERIFIED (caveat: 3 symbols failed all APIs) |
| stocks-daily-stocksunify | 51851544507 | active | GREEN_VERIFIED (caveat: 2 push rejects, masked git add) |
| stocksunify2-ledger-port | 51850416329 | active | GREEN_VERIFIED (commit + push) |
| stocksunify2-pull | 51952951377 | active | GREEN_VERIFIED (10 picks written + push) |
| strategy-forward-tester | 51963539530 | active | GREEN_VERIFIED (caveat: crypto RSI-2 leg wrote 0 picks) |

Tally: 8 GREEN_VERIFIED (all with caveats), 0 BY_DESIGN, 0 RED, 0 SILENT_FAILURE.

## Notes worth carrying forward

- `strategy-forward-tester`: every Binance mirror failed for BTC/ETH/SOL/BNB and the CRSI-2 leg wrote 0 picks
  while the job stayed green (carry and TSMOM legs did write: 6 carry, 8 futures, 4 bonds).
- `stale-branch-cleanup`: on a schedule `context.payload.inputs` is undefined, so `dry_run` falls back to
  `true` - the weekly tick can never delete. Two branches listed by `listBranches` 404 on `compare`
  (`backup/repo-clean-unbacked-2026-11-24`, `gh-pages`).
- `stocks-daily-stocksunify`: recovered from a ref-lock race and a `fetch first` reject, landing on attempt 3;
  its `git add ... || true` would hide a future staging failure.
- `stocks-daily` / `stocks-daily-stocksunify`: `NAKD`, `SQ`, `SPLK` fail every data API.

## Not done

No `meta.json` verdict bump, no `INDEX.json` promotion, no workflow change, no PR/issue comment, no merge,
no branch cleanup.
