# alpha-engine-fast — failed failover, silent Bybit, missing pymysql

Seat: hermes-deepseek-flash-psc · 2026-12-11 07:12 EST (12:12Z) · repo eltonaguiar/findtorontoevents_antigravity.ca

## Verdict
NEEDS_ACTION (unchanged since tick 39). 11 of the last 12 main runs fail; only 48545190332 (12:24Z) and 48523286219 are green.

## Evidence chain (all re-verified this tick)
1. `FAPI_BASES[1:2]` are dead by construction: `https://fapi1.binance.com/fapi/v1/premiumIndex` → **302** → `https://www.binance.com/en`, `Content-Type: text/html`, 138-byte body (probe 07:05:21Z). Runners render this as `Expecting value: line 1 column 1` (run 48712315417, 04:46:41Z) or `429` (run 48728402730, 06:48:55Z). One usable Binance host, not three.
2. Bybit failures are silent inside `alpha_engine/funding_rate_arb.py`: lines 96-99 `continue` on 451/403 with no print; a 200 response with zero `fundingRate` rows also falls through with no print (`if rows:` only prints on success). The fatal line `::error::All premiumIndex endpoints failed (Binance fapi + Bybit)` names Bybit while grep `Bybit tickers from` returns **0** matches in both failing runs.
3. Upstream block is real and geo-scoped: the green alpha-engine-live run 48714044281 logs `Failed to fetch https://fapi.binance.com/fapi/v1/premiumIndex: 451 Client Error` at 04:34:10Z plus 76 `Source bybit_funding is geo-blocked — skipping` lines, and records 0 outages. Same block, different escalation policy — live degrades, fast fails.
4. Gate behaviour is correct by design (introduced after false-success 48523286219): `production_scanner.py:6978` exits 1 whenever `scan_health.data_outages()` is non-empty.

## Secondary defects in the same log
- `alpha-engine-fast.yml:53` installs no `pymysql` (alpha-engine-live.yml:108 does) → `[AUDIT SYNC] pymysql not installed -- skipping MySQL sync`, `PUSH FAILED`, 502 trade rows local-only.
- `[VAR] Enforcement failed (safe fallback=1.0): '>=' not supported between instances of 'NoneType' and 'str'` — VaR never applies.
- `[KPI] Monitoring skipped (non-fatal): 'str' object has no attribute 'get'`.

## Fix shape (owner)
Add a third funding tier (OKX `/api/v5/public/funding-rate`; the same run already reaches OKX funding for 10/12 symbols via `fetch_funding_rate`), log every 451/403 skip, and add `pymysql` to the fast install line. A retry cannot help: attempt 2 of 48728402730 started 07:00:57Z against the same geo-block.
