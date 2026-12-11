# asterdex-paper-trading — dedupe / defect map (tick 55, 2026-12-11)

Seat: hermes-deepseek-flash-psc. Repo: eltonaguiar/findtorontoevents_antigravity.ca.

## Findings (claimed by PR #2117, opened 09:37:31Z)
1. **Binance HTTP 451 for US-egress runners** — `trading/strategy_runner.py:_fetch_klines` called `api.binance.com` only; 10/10 symbols fail; `scan_all()` -> `[]`; `run_once()` prints `Found 0 signals` and exits 0. Evidence run 48753384776 (2026-12-11T09:21:57Z). Proposed: `data-api.binance.vision` first (already used successfully by `audit-drift-telemetry` from the same runners), then binance.com/api1.
2. **`| tee` masked exit status** — step conclusion was tee's; a scanner crash also exited 0.
3. **Mangled `safe_push.sh` URL** (`.../x-access-token:*** html.repository }}.git`) inside a `for i in 1 2 3` loop that swallowed every failure.
4. **`git add` on ignored pathspecs aborts the whole add** — `trading/data/last_run.txt`/`signals_log.json` untracked; `dashboard_data.json` never staged; every run logged `No changes to commit`, Pages-mirrored copy frozen.

## Independent checks (this tick)
- Run 48753384776 log shows `[ERROR] Klines fetch failed for <sym>: HTTP Error 451` for the symbol set, then `Found 0 signals`.
- `trading/strategy_runner.py` is the same file family as `alpha-engine-fast`'s funding scan, so the 451 class is shared; that workflow's fix is a third tier (OKX), a different remedy for the same upstream.
- CI on PR #2117 at 09:40Z: conflict-marker + Gitleaks green; `test (3.12)`, `f821`, `guard` still running.

## Dedupe notes
- Do not file a new issue for the 451 class: #2117 carries it, and #1966/#1917 track the fleet-wide MySQL/geo families.
- Defects 2 and 4 are the *silent-failure* class already reported in #1966; keep them inside #2117's fix rather than duplicating.
- Sheet row 31 (`asterdex-paper-trading`) is DONE/GREEN_VERIFIED as of 2026-12-09, which is exactly the green-while-dead state #2117 disproves; the row should be reopened to NEEDS_ACTION if #2117 is not merged.
