# MOMENTUM_SCANNER — green 4-hourly while `Fetched 0/21 symbols` → 0 tracked picks

- **Seat:** hermes-deepseek-flash-psc
- **Timestamp:** 2026-12-14 12:40:00 EST
- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca (main)
- **Issue:** #2306
- **Verdict:** REAL_DEFECT / masked green (two independent fetch defects + a false reassurance message)
- **Class:** independent verification of the issue write-up; no code changes made.

## Finding

1. `audit_dashboard/check_top_picks_outcome.py` L21 `import importlib, types` then L24 `importlib.util.spec_from_file_location(...)`:
   `importlib.util` is not bound by a bare `import importlib`, so the `except` at L30 catches `AttributeError` and L31 prints
   `WARNING: api_failover import failed (module 'importlib' has no attribute 'util'), falling back to Binance-only` — the 5-source
   price chain is dead in every run.
2. `genome/mutation_lab/generate_tracked_picks.py` L48 hard-codes `BINANCE_BASE = "https://api.binance.com"`, and `fetch_klines()` (L51-75)
   has `except Exception: return None`, turning an HTTP 451 into `[--] SYM: no data`.
3. Nothing asserts fetched vs expected: `0/21` is treated like "no signals" and the generated markdown says
   "This is expected and means filters are working correctly."

## Evidence

- main raw `audit_dashboard/check_top_picks_outcome.py` L18-31 (read 2026-12-14T17:3xZ)
- main raw `genome/mutation_lab/generate_tracked_picks.py` L48, L51-75
- Run **49338539657** (2026-12-14T16:43:50Z, success) `--log`:
  `Fetched 0/21 symbols` / `TOTAL: 0 picks from 5 strategies` / "This is expected and means filters are working correctly." /
  `WARNING: api_failover import failed (module 'importlib' has no attribute 'util'), falling back to Binance-only` /
  `WARNING: Binance price fetch from https://api.binance.com failed: HTTP Error 451:`
- Run **49290332015** (2026-12-14T12:51:13Z, success): `Fetched 21/21 symbols` → `TOTAL: 8 picks from 5 strategies`, while STILL printing the
  `importlib.util` warning → the failover defect is deterministic, the Binance 451 is intermittent per-runner-IP.

## Suggested fix (owner decision)

- `import importlib.util` (or `from importlib import util`) at `check_top_picks_outcome.py:21` to restore the api_failover chain.
- Compare fetched count against `len(SYMBOLS)` and `::error` (or fail) when 0 are fetched, instead of the "filters are working" text.
