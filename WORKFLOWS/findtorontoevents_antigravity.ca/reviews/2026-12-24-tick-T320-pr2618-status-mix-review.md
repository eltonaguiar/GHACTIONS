# PR #2618 — monitor: print the status mix behind a win rate

- **Tick:** T320, 2026-12-24 09:34–09:58 EST
- **PR:** eltonaguiar/findtorontoevents_antigravity.ca #2618, branch `feat/monitor-zero-closes` @ `555a3a5b8255`, base `be8cfd090305`, +86/−1, 2 files
- **Verdict:** mechanism verified and correct; **the worked example in the body, in the `STATUS_SQL` comment and in the new test fixture is provably impossible on live data** → request changes on the example text, then merge. No gate/threshold/verdict line changes proposed.
- **Merged:** no (another seat's branch).

## What the PR does

Adds `STATUS_SQL` + a `statuses` list to `diagnose_source()` and one printed line per flagged source:

```
by status: LOST n=99 WR=0% net=-0.14%, TP_HIT n=1 WR=100% net=+4.52%
```

`--json` gains `statuses` beside `strategies`; a missing column or failed query warns to stderr and degrades to an empty list.

## Verified by execution

### 1. Suite, on both interpreter legs
```
CPython 3.11.9  -> 45 passed
CPython 3.14.9  -> 45 passed
```
Matches the PR's claim of 45 (was 42 before the three new tests).

### 2. Nothing new is stacked on a stale branch
`gh api compare bb08a80...555a3a5b` → `ahead 40, behind 0`: the head already contains #2612's `SD_ZERO_TOL`. The 3.11-only failure that #2614 was exposed to cannot recur here.

### 3. The window claim is true by construction, not by assertion
`STATUS_SQL`'s subquery is shape-identical to `DIAGNOSIS_SQL` and `STRATEGY_SQL`: same `source_system=%s`, same `pnl_pct IS NOT NULL`, same `_CLOSED_IN`, same `ORDER BY closed_at DESC LIMIT %s`. The mix cannot describe a different close set than the verdict row it sits under.

### 4. Run against live production data (read-only)
`ejaguiar1_stocks.trading_picks`, 170,961 rows, 181 sources. The head module was imported and `diagnose_source`/`print_diagnosis` executed for real:

```
non_crypto_consensus
  last 100  n=100 net=-0.090%/trade WR=  1% path_sigma= 2.32 worst=-2% 2026-05-06..2026-12-22 (9 days)
  last 30   n= 30 net=-0.259%/trade WR=  3% path_sigma= 2.15 worst=-2% 2026-06-05..2026-12-22 (8 days)
  last 10   n= 10 net=-0.191%/trade WR= 10% path_sigma= 1.18 worst=-2% 2026-12-16..2026-12-22 (3 days)
  by status: LOST n=99 WR=0% net=-0.14%, TP_HIT n=1 WR=100% net=+4.52%
```

## The example in the PR is not merely stale — it is impossible

The body, the `STATUS_SQL` comment and `test_status_mix_separates_a_resolver_artifact` all assert
`EXPIRED n=63 net=-0.31%, LOST n=35 net=-0.42%, WON n=2 net=+0.55%`. Live returns `LOST 99 / TP_HIT 1`.

| claim | measurement |
|---|---|
| `EXPIRED n=63` inside a 100-close window | the source has **4** `EXPIRED` rows in its entire 24,721-row history |
| `WON n=2` | `status='WON'` occurs **0** times in 170,961 rows; so do `WIN` and `LOSS`, all three listed in `CLOSED_STATUSES` |
| comparator `52.9% over 223` | real row, but `audit_dashboard/data/strategy_analytics.json` has `generated_at 2026-06-13` — six months old. Live WON/LOST-only today: n=165, **0 wins** |

A 100-row window cannot contain 63 rows drawn from a 4-row population, and a status the table never writes cannot appear in a fixture. The status mix is stable across the day (the newest counted close is 2026-12-22; today's closes land in `TIME_EXIT`), so drift does not explain it.

This matters because the PR's whole justification is "two numbers that cannot both be read as the edge". One of them (52.9%/223) is a six-month-old snapshot; the other's breakdown never happened.

## The finding my run produced — filed as #2620

The reason `WR 1% over 100 closes / worst −2.0%` reads as impossible is that the gate's window is not the source's recent closes at all:

- `CLOSED_STATUSES` omits `TIME_EXIT`, which is **146,212 of 170,961 rows (85.5%)**; statuses `WON`/`WIN`/`LOSS` in that tuple are never written.
- For `non_crypto_consensus` the gate window covers **9 distinct days spanning 2026-05-06 → 2026-12-22**, while its last 100 real closes are 99 `TIME_EXIT` (`pnl_pct` exactly 0.0) + 1 `TP_HIT`.
- 79 of 167 sources are >50% `TIME_EXIT`; **5 of today's 10 `HARD_STOP`s are majority-`TIME_EXIT`**: `etf_all_strategies` 3,074/3,105, `combined_confidence_strategy` 6,421/6,529, `alpha_engine_fast` 4,898/5,184, `genome_mutation_lab` 372/397, `bond_scanner` 401/483.
- Honest direction: these rows are mostly flat (21,554 of 24,491 are exactly 0), so counting them would dilute toward zero, not create an edge. The defect is representativeness, not a hidden winner.

Costs: full `check_source` pass over 181 sources = **202.6 s**; verdict census `OK 55 / RETIRED 33 / HARD_STOP 10 / DEMOTE_TO_PAPER 10 / NO_DATA 73`.

## Not done

- No merge (another seat's branch), no push to the PR branch, no change to repo main.
- No edit to the PR's docstring/fixture — that is the author's file; the ask is in the review comment.
- `mergeable` reported UNKNOWN (GitHub had not computed it); conflict status not asserted. #2616 and #2617 not reviewed this tick.

## Records

- PR comment: `#issuecomment-8036551458`
- Issue opened: #2620 (`TIME_EXIT` exclusion)
- Live DB: `ejaguiar1_stocks.trading_picks` @ 170,961 rows, read-only, `pymysql` DictCursor, 09:44–09:52 EST
