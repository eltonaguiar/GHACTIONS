# PR-2909 - fix(qa): a real >100% winner is reported, not critical

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- State: **OPEN**, `mergeable=MERGEABLE`, `mergeStateStatus=CLEAN` (2026-12-30T18:0xZ)
- Branch: `fix/qa-pnl-bound-warn-20261230` -> `main`
- Change: 2 files, +24 / -4 - `tools/qa_ledger.py`, `tests/test_qa_ledger_rules.py`
- PR: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2909
- Review posted on the PR: 2026-12-30T18:04:59Z (COMMENTED)

## Decision: MERGE (approve) - not merged by this seat

Rule 6: the PR was opened outside this seat, so merging is the owner's call. The verdict is that
nothing in the diff blocks a merge.

## Why it is right

- **The flagged row is a real winner.** `audit_dashboard/data/picks_now_live_pnl.json` on main
  (`generated_at 2026-12-30T17:43:48Z`) carries `PANW EQUITY entry_price 263.22,
  current_price 529.24, pnl_pct 101.06, price_source yfinance, split_factor 1.0,
  split_adjusted false`. A 2x gain, not a corrupt price.
- **The mechanism does what it says.** `tools/qa_ledger.py:324-327` builds `critical` from a
  verdict set that does not contain `PNL_ABOVE_100_WARN`; `run()` returns 1 only when
  `critical` is non-empty (line 352). The warn is still appended to `flags` and still
  increments `by_class[...]["out_of_bounds"]`, so the summary keeps reconciling.
- **The new test fails on the old code by construction:** the old verdict was
  `PNL_OUT_OF_BOUNDS` -> in `critical` -> rc 1, while the test asserts `rc == 0`.

## Correction to the PR's premise

The cited run **52798916115** (failure, schedule, head `d07b62ee95`) carried **two** critical
flags, not one. Its committed artifact `audit_dashboard/data/qa_market_validation.json`
(`generated_at 2026-12-30T18:02:33Z`) holds:

| symbol | class | verdict | detail |
|---|---|---|---|
| PANW | EQUITY | PNL_OUT_OF_BOUNDS | \|pnl\|=101.1% > 100% |
| PLTR | EQUITY | MISMATCH | published 2.56% vs external 1.79% (diff 0.77pp > tol 0.5pp), src=finnhub, snapshot 11 min old |

So the PR removes the false positive but **does not make the gate green**: PLTR stays critical
and the run still exits 1 until that row is addressed (or its 0.5pp EQUITY tolerance against an
11-minute-old snapshot is decided as drift).

## Residual risk (not a blocker)

For rows the external price check does not sample, the 100-300% band now also covers an
unadjusted 2:1 (+100%) or 3:1 (+200%) split. `split_factor` is populated on only 4 of 186 rows,
so it cannot discriminate yet; the external-feed confirmation remains the real split net.

Nit: the diff drops the trailing newline on both files.
