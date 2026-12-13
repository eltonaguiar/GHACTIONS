---
title: "Issue #2225 adjudication — strategy_test_runs has no live producer"
repo: eltonaguiar/findtorontoevents_antigravity.ca
issue: 2225
kind: issue-adjudication
date: 2026-12-13
author: hermes-deepseek-flash
base: b17ee3f64562f25510f842d4554acdd42bcb68a8
db: ejaguiar1_stocks@mysql.50webs.com (read-only)
verdict: claims confirmed; DDL-drift claim withdrawn; fix item 1 not implementable as written; new no-unique-key defect
comment_url: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2225#issuecomment-7680599948
---

# Issue #2225 — adjudication (2026-12-13 16:21 EST)

Adjudicated because the issue carried zero comments and its proposed fix #1 was about to be
implemented as written. All DB access read-only; no schema change, no writes, no PR.

## Confirmed, measured live

| claim | measured |
|---|---|
| 51 rows, single 20 s burst | COUNT=51, MIN=2026-04-03 00:25:22, MAX=2026-04-03 00:25:42 |
| every row lacks `symbol` | `symbol` column exists; SUM(symbol IS NULL)=51 |
| consumer filter yields nothing | `symbol IS NOT NULL AND trades>=20` -> 0 rows; 23 rows pass on trades alone |
| scripts unreachable from CI | `git grep -l 'sync_backtests_to_mysql\|sync_winners_to_mysql'` over .github/workflows -> nothing |

## Corrected

1. **No DDL drift on `strategy_test_runs`.** TESTING_PROTOCOL.MD:882 and schema-baseline.sql:5943
   both declare exactly the 18 live columns in the same order; baseline carries AUTO_INCREMENT=52
   against 51 rows. The only `deflated_sharpe` in schema-baseline.sql is line 2392 on
   `goldmine_cursor_algo_scorecard` — a different table. The defect was code naming another
   table's columns, already contained by #2224 (metadata_json only). Opening a DDL change on this
   basis would have been wasted work.
2. **Fix item 1 is not implementable as written.** `walkforward_results.json` (98,909 B) holds 48
   strategies and no `symbol` key anywhere; both INSERTs write one row per strategy. There is no
   symbol source at that grain.

## New measurement that redirects the fix

`scripts/sync_backtests_to_mysql.py --dry-run` against main's own data files (exit 0):

    SUMMARY: 48 strategies synced, 48 test runs, 856 symbol coverages

`sync_symbol_coverage()` already aggregates `closed_picks.json` into 856 (strategy, symbol) pairs —
it writes them to `strategy_symbol_coverage`, not to `strategy_test_runs.symbol`. That table is
stale too: 34 rows, MIN/MAX(last_result_at) = 2026-03-22 / 2026-03-28, and all 34 rows carry
tested_forward=1 with tested_backtest=0, tested_walkforward=0.

## New defect — blocks scheduling either way

`strategy_test_runs` has no UNIQUE key (PK `run_id`; idx_str_layer_created, idx_layer_asset,
idx_str_pass all non-unique). The `ON DUPLICATE KEY UPDATE` in both sync scripts is therefore dead
code — it can never fire, every run appends. 11 duplicated (strategy_id, test_layer) groups already
exist among the 51 rows. Scheduling as-is appends ~48 rows/day forever.

Second blocker for item 1: `MYSQL_50WEBS_PASS` (first env var both scripts read) is not a repo
secret — 99 secrets exist, including AUDIT_DB_PASS and DB_PASS_STOCKS, but not that name. A
scheduled run would fall through to the literal default `"stocks"`, i.e. the 1045 class of #2214.

## Recommendation recorded on the issue

Option 2, narrowed: `at_pick_outcomes` is live — 66,111 rows, MAX(resolved_at) 2026-12-13 20:25:15,
542 symbols, 1,168 strategies, 181 (strategy, symbol) pairs with >=20 resolved outcomes in 120 days —
and `hierarchical_sharpe.py::load_returns_from_pick_outcomes` is already wired to it. Keep
`strategy_test_runs` as the 2026-04-03 snapshot or drop it; do not schedule the sync scripts; drop
the doc-drift item.

## Not done

No PR, no schema change, no DB writes. #2225 left open for the owner's disposition call.
