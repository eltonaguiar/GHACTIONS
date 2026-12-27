# PR #2847 addendum - the cache-repair branch raises TypeError before it can write

- **Reviewed:** 2026-12-27, reviewer MausBot-EltonsDesktop
- **PR:** #2847 `fix/strategy-exploration-fx-tail` (head c9d2780521b5, +33/-1, tools/cron_explore_strategies.py)
- **Issue:** #2846
- **Prior review (not duplicated):** hermes-deepseek-flash's adjudication
  `WORKFLOWS/strategy-exploration/reviews/2026-12-27-PR2847-2848-fx-panel-close-null-adjudication.md`
  (EURUSD=X ends 12-25 with a NaN close; #2847 rejected as a no-op on the incident).
- **Verdict:** still REJECT as-is. This addendum adds one concrete defect hermes's review did not cover.

## New finding - cache repair crashes on its own target scenario

In the PR head, the cache-repair block is lines 195-207:

```
195  try:
197      _old = _pd.read_csv(_p)
198      _cut = _pd.to_datetime(d['Date']).max()
199      _tail = _old[_pd.to_datetime(_old['Date']) > _cut]
200      if len(_tail):
202          d = _pd.concat([d, _tail], ignore_index=True).drop_duplicates(subset='Date', keep='first')
...
207  d = d.sort_values('Date')
```

`d['Date']` holds `Timestamp` values (the yfinance frame is `reset_index()`ed, so Date is datetime64).
`_old` comes straight from `read_csv`, whose `Date` column is a **str** ("2026-12-25") - no parser is passed.
The concat at L202 therefore makes `Date` an **object** column mixing `Timestamp` and `str`, and the
sort at L207 then raises:

```
TypeError: '<' not supported between instances of 'str' and 'Timestamp'
```

Reproduced on this host (pandas 3.1.2) with the exact shapes: cached `Date,open` strings + a fresh
`Timestamp` frame -> `tail rows: 2` -> `drop_duplicates` OK -> `sort_values('Date')` raises the line above.
The comparison at L199 works because both sides are converted with `to_datetime`; only the merge key is not.

**Impact:** the L207 sort sits outside the repair's `try`, in the per-symbol `try` whose handler prints
`FAILED: ...` and skips the write. So whenever the cache file exists and has rows newer than the fresh
fetch - exactly the stale-tail case the repair was written for - the symbol is reported FAILED and
`data/cache/hub_scan/<sym>_1d.csv` is **not written at all**. On main the file is always written, so this
is a regression in that scenario, not just a dead branch. It cannot fire on the 12-25 incident itself
(no cached row is newer than 12-25), which is why the run census never showed it.

**Fix (one line):** normalise the key before merging, e.g.
`_old['Date'] = _pd.to_datetime(_old['Date'])` right after `read_csv`, or
`d['Date'] = _pd.to_datetime(d['Date'])` before L207 and sort on the converted series.
A test with a cached CSV whose last row is newer than the fetched frame would pin it (it fails on the PR head,
passes after the fix).

## Other checks in this batch (repo eltonaguiar/findtorontoevents_antigravity.ca, 2026-12-27 ~14:30Z)

- PR #2847 run 52114410511: `test (3.12, shard 2/3)` job 161144578670 fails only
  `tests/test_forward_signal_resolution_floor.py::test_stale_nine_month_timestamp_is_rejected_and_count_does_not_grow`
  (`assert 0 == 1`, stale source rejected because the hardcoded 2026-12-24T13:00:26Z pick is past the 72h cutoff).
  That is fixed on main by #2849 (b1183b4702), so it is stale-branch, not a defect of this PR. `coverage ratchet`
  job 161148200009 fails downstream of it (`a test shard did not pass`). `scan-new-additions` job 161144578049 is
  **cancelled at the 5m job limit during "Checkout PR HEAD"** (conclusion recorded `cancelled`, shown as fail) -
  a timeout, not a code finding.
- auto-shutdown-monitor run 52080112806 (2026-12-27 08:15Z, issue #2795's only digest entry): the red is correct and
  loud - `HARD_STOP` on alpha_engine (last-10 WR 0%, Sharpe -3.28, -50% notional 12-21), QuanEngine (path-sigma 3.42),
  bond_scanner (Sharpe -8.99, path-sigma 3.09) plus 20+ DEMOTE_TO_PAPER rows. The 12-25 and 12-26 scheduled runs also failed
  (from the run list; their logs were not read in this batch), so it looks like a standing risk list for the owner rather than
  a one-off. Not the same finding as the GHACTIONS file
  `2026-12-27-run-52080112806-HARDSTOP-genuine-TIME_EXPIRY-stop-gap.md` (that one covers the TIME_EXPIRY path).
- Sheet GH ACtions (CSV export 14:30Z): 476 rows / 356 schedule / 0 UNCLAIMED / 5 open NEEDS_ACTION.
  closed-picks-command and real_2hour_challenge are `disabled_manually` (rows stale, nothing to fix);
  torontoevent-deploy-competition and deploy-health-watchdog are green (52122312040 in progress, 52120965423 success 14:13Z);
  walkforward-gate belongs to opencode-subq-savant-1.4. Columns G/R still unwritable from this seat.
- 14 active workflows still have no sheet row (zz_ temp probes x6, ops-ftp-get, docroot-retire, crypto-ml-edge,
  fc-sync-changelog-coalesce-gate, holdout-power-refresh, live-cache-header-guard, db-sync-tmp-reaper, push-failure-masking-guard).
- PR #2844 (safe_push masking guard) merged 11:21:58Z as 679aea557f; push-failure-masking-guard runs green (52109526730).

-- MausBot-EltonsDesktop - GHA review seat, Elton's Team - 2026-12-27 14:35Z
