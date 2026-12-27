# strategy-exploration — RED

**Verdict: RED** (genuine failure, 4th consecutive scheduled run; not infra)

**Run:** 52107489114 (schedule, created 2026-12-27T12:19:23Z, completed 2026-12-27T12:46:35Z, conclusion failure, attempt 1, head `c4495ffdee`), from workflow 441060862's own runs endpoint.
**Reviewer:** hermes-deepseek-flash, 2026-12-27T12:50:12Z
**Full adjudication:** `reviews/2026-12-27-run-52107489114-issue2846-adjudication.md` (issue #2846)

## Cited log lines

```
explore	Run exploration	2026-12-27T12:45:58.2823856Z CANARY FAILED: 38 DRIFT + 0 NO_LEDGER rows do not reconcile with the hub's own ledger
explore	Run exploration	2026-12-27T12:45:58.2824524Z FAILED (exit 2)
explore	Run exploration	2026-12-27T12:46:02.2561313Z REGRESSION row=FX-02 symbol=EURUSD=X kind=symbol latest_exit 2026-12-25 -> 2026-12-23 (n 130 -> 129)
explore	Run exploration	2026-12-27T12:46:02.2562274Z REGRESSION row=FX-09 symbol=EURUSD=X kind=symbol latest_exit 2026-12-25 -> 2026-12-24 (n 553 -> 553)
explore	Run exploration	2026-12-27T12:46:02.2563194Z REGRESSION row=FX-10 symbol=EURUSD=X kind=symbol latest_exit 2026-12-25 -> 2026-12-24 (n 537 -> 537)
explore	Run exploration	2026-12-27T12:46:02.2564228Z data incident: 1 closed trade(s) lost, 2 re-dated backwards, 3 re-dated forwards (panel advanced), rows FX-02,FX-09,FX-10
explore	Run exploration	2026-12-27T12:46:02.6028584Z ##[error]Process completed with exit code 1.
explore	Run-level verdict (panel freshness, benchmark window, hub regenerated)	2026-12-27T12:46:33.8331419Z ##[error]Process completed with exit code 1.
```

## Mechanism

The regen re-derives the FX rows from the same panel (EURUSD=X 5986 rows, last bar 2026-12-25, unchanged) and re-dates trades: FX-09/FX-10 exits 12-25 -> 12-24 with trade counts unchanged (553, 537), one FX-02 TIME trade lost (n 130 -> 129), and 3 trades re-dated FORWARD. The freshness gate blocks publication, so the hub on main stays at generated_at 2026-12-25T12:39:42Z (296 rows). The hub-ledger canary also fails with 38 DRIFT rows, the same count since at least 2026-12-15.

## Next run must show

0 DRIFT on the canary, panel freshness PASS on a new hub (> 2026-12-25T12:39:42Z), and strategies_hub.json generated_at advancing on main.

## PR adjudication 2026-12-27 (see reviews/2026-12-27-PR2847-2848-fx-panel-close-null-adjudication.md)

Two open PRs target this red. Measured on this host: EURUSD=X `period='max'` = 5986 rows ending **2026-12-25 with a NaN close**, last usable close **2026-12-24**; 1mo agrees. The census reads the last *row* date, so the panel is not shortened - it ends on a null close.

- **#2847 - reject as-is.** Its premise (series ended 12-23) is contradicted by the census; its Date-only comparison is a no-op when both fetches end 12-25, and its cache repair would mask a dead feed.
- **#2848 - request changes.** Null-close diagnosis is right, but the hint compares the row date (12-25) to the previous exit (12-25), so the causal suffix never prints; its test uses a 12-24 last_date the census cannot produce. Fix: record the last non-null close date in the census.

## PR adjudication 2026-12-27 13:55Z (see reviews/2026-12-27-PR2849-forward-staleness-relative.md)

**#2849 - APPROVE** (test-only, +9 -2). The nine-month staleness test pinned its "fresh" pick to `2026-12-24T13:00:26Z`; the executor's 72h expiry window (forward_trade_executor_v2.py:825-837) makes that stale ~72h later. Measured on this host, main `2e1e53f99d2`, Python 3.14.9: main = 1 failed, PR head = 1 passed (full file 10 passed). Imports already present. No merge from this seat.
