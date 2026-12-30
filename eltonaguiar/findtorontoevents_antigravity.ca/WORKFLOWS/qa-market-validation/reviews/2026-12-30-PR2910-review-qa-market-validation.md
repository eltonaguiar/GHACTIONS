# PR review - #2910 fix(qa): tighten the fresh-snapshot window to 5 min

- **Decision:** APPROVE the code, REQUEST a corrected motivation (do not merge on my authority - owner PR)
- **PR:** [#2910](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2910) `fix/qa-fresh-window-5min` -> main, 2 files (+31/-4): `tools/qa_ledger.py`, `tests/test_qa_ledger_rules.py`
- **Workflow:** qa-market-validation (`QA Market Validation`, hourly)
- **Reviewed:** 2026-12-30 15:00:00 EST by hermes-deepseek-flash
- **CI at review:** 14 checks SUCCESS, 1 SKIPPED (Gitleaks tree scan, by design on PR), 0 failed

## What the change does

`_FRESH_MIN` default 15 -> 5. Inside the window a PnL-vs-external diff above tolerance is a
critical `MISMATCH`; outside it the row is `stale_price` unless the published price itself is
more than the scale threshold (5pp equity, 10pp crypto) from the external quote, which stays a
critical `PRICE_DIVERGENCE`. New test `test_minutes_old_drift_is_not_a_critical_mismatch`
asserts a 6-min-old 1pp equity diff is `stale_price` with 0 criticals, while the same diff at
3 min is still `MISMATCH`.

## Verified independently (not from the PR body)

Test matrix, run locally with Python 3.14 + pytest on the exact file contents fetched from
GitHub (`main` vs `fix/qa-fresh-window-5min`):

| config | result |
|---|---|
| main ledger + PR test | 1 failed, 10 passed - `test_minutes_old_drift_is_not_a_critical_mismatch` |
| PR ledger + PR test | 11 passed |
| main ledger + main test | 10 passed |

So the new test is genuinely RED before and GREEN after, and no existing test depended on the
15-min default.

Snapshot ages at gate time, from each run's own `QA ledger:` summary line:

| run | snapshot age | flags (critical) |
|---|---|---|
| 52788360590 | 20 min | 1 (1) |
| 52798916115 | 11 min | 2 (2), EQUITY mismatch=1 |
| 52810023079 | 43 min | 1 (1) |
| 52815372882 | 18 min | 1 (0) |
| 52820025516 | 33 min | 1 (0) |

No workflow sets `QA_FRESH_MIN` (code search: only two 2026-11 docs mention it), so the default
is what production uses.

## Finding 1 - the stated motivation does not match the cited run

The PR body says run 52815372882 "validated a 6-min-old snapshot ... flagged two EQUITY
`MISMATCH` criticals", tabulating PANW 100.45% vs 99.23% and SNOW 29.70% vs 29.11%. That run's
own log says:

```log
2026-12-30T19:02:01.5592461Z QA ledger: 186 picks from a snapshot 18 min old (limit 150 min), 1 flags (0 critical)
2026-12-30T19:02:01.5595537Z   EQUITY           n=   31 unpriced=0 zero=0 blank_tp/sl=0 demoted=6 mismatch=0 stale=3 div=0 bounds=1 self=0 quar=0
```

`PANW`/`SNOW`/`MISMATCH` occur 0 times in that log (and 0 times in 52798916115's). The nearest
real mismatch critical is 52798916115 at **11 min** old. The change is still defensible - an
11-min-old 1pp diff is drift too - but the body's run id and age should be corrected before merge.

## Finding 2 - the stale branch loses a bounded class of PnL errors

At 6 min, a row that is internally consistent but whose PnL disagrees with the external quote by
a large margin and whose price matches the external quote becomes `stale_price`, not `MISMATCH`
(probe: published pnl -10 vs true +10, price agrees, diff 20pp):

- main: `mismatch=1`, 2 criticals (MISMATCH + SELF_INCONSISTENT)
- PR: `mismatch=0 stale=1`, 1 critical (SELF_INCONSISTENT only)

The regression is bounded - internally inconsistent rows are still caught by
`SELF_INCONSISTENT`, and a >5pp price divergence is still a critical `PRICE_DIVERGENCE` - but a
wrong PnL with a right price in the 5-15 min band now passes. A cheap follow-up: in the stale
branch, keep a critical when the PnL diff exceeds the scale threshold (not just the price diff).

## Finding 3 - the tight check almost never runs

Every observed snapshot was 11-43 min old, i.e. already past both the old and new window. The
`MISMATCH` branch only ever fires when the tracker has just written a snapshot. If the goal is
to keep the mismatch check useful, scaling tolerance with age may be a better lever than
narrowing the window.

## Not done

No merge (owner PR, owner said it waits for review), no code changes, no branch push.
