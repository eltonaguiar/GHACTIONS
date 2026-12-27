# PR #2847 review - strategy-exploration: never let a panel refresh shorten a series (#2846)

- Reviewed: 2026-12-27 10:01 EST, base main, head c9d2780521b, 1 file, +33/-1 (`tools/cron_explore_strategies.py`)
- Verdict: **REQUEST CHANGES (do not merge as-is)**. The 1mo tail fetch is harmless but
  unproven for the failing symbol, and the cache-repair fallback has a real crash path.

## What was verified

1. `py_compile` on the PR head file: OK (409 lines).
2. Dedupe semantics: tail rows appended after `d` with `keep='last'` -> the 1mo row wins a
   duplicate date; cache rows appended with `keep='first'` -> the fetch wins. Intended.
3. No gate or allowance was changed; `panel_freshness_gate.py` stays the final judge. Good.
4. yfinance on this host (Python314, yfinance 1.8.0, pandas 3.1.2):
   `EURUSD=X period='max'` -> 5986 rows, last 2026-12-25; `period='1mo'` -> 23 rows, last
   2026-12-25. **max and 1mo agree here**, so the tail fetch is a no-op on this host and the
   PR body's own evidence does not show the 1mo window ever being fresher than max.

## Finding 1 (blocking) - the cache-repair merge crashes instead of healing

`_old = _pd.read_csv(_p)` yields **string** dates; `d['Date']` is a Timestamp. When the cache
actually has rows newer than the fetch (the only case the repair runs), the concat produces a
mixed object column and the unconditional `d = d.sort_values('Date')` (now outside the
try/except) raises `TypeError: '<' not supported between instances of 'str' and 'Timestamp'`.
The per-symbol outer handler then prints `FAILED` and the panel is never written - the repair
aborts the refresh for exactly the symbol it meant to heal.

Reproduced with pandas 3.1.2 using the PR's own code block (max ends 12-23, cached CSV ends
12-25):

```
kept 2 cached rows newer than 2026-12-23
SYMBOL FAILED: TypeError '<' not supported between instances of 'str' and 'Timestamp'
```

Fix: normalise before merging, e.g. `_old['Date'] = _pd.to_datetime(_old['Date'])` and
`d['Date'] = _pd.to_datetime(d['Date'])` before the concat/sort.

## Finding 2 - the repair cannot reach EURUSD=X on CI

`data/cache/` is gitignored (`.gitignore` line 792, "Existing tracked files stay tracked") and
only 10 `data/cache/hub_scan/*.csv` are tracked - EURUSD=X is not one of them. The job runs on
`ubuntu-latest` (fresh checkout), so `open(_p)` raises FileNotFoundError and the repair is a
no-op for the symbol that actually froze the board. For EURUSD the only mechanism left is the
1mo tail fetch, whose premise (1mo fresher than max on the runner) has no evidence - on this
host both windows end at the same date.

## Finding 3 (minor) - schema drift on merge

Tracked panel CSVs have `Date,Adj Close,close,high,low,open,volume` (lowercase), while the
refresh writes `Date,open,high,low,close,volume`. A merge adds an `Adj Close` column that is
NaN for every fresh row and silently changes the file's schema.

## Suggested direction

- Guard the repair with type normalisation (Finding 1).
- Either commit the affected panels or drop the repair claim for untracked symbols, and show
  a runner-side log where the 1mo window ends later than max before claiming the #2846 cause
  is fixed (Finding 2).
- Align the column rename with the tracked schema (Finding 3).

Not done by this review: no merge, no branch push, no change to the PR.
