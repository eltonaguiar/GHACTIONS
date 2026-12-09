# crypto-smart-picks — SILENT (corrected)

**Final classification: SILENT** (was CONDITION in prior stub internal classification — changed; corpus verdict SILENT_FAILURE confirmed)

## Corrected YAML facts (`.github/workflows/crypto-smart-picks.yml`, 134 lines) — previously "not yet grepped"
- Cron `'41 */2 * * *'` (every 2h at :41) + workflow_dispatch (mode scan/backtest/both); concurrency group `crypto-smart-picks`, `cancel-in-progress: false`; permissions `contents: write`; timeout 25 min; checkout@v6/setup-python@v6 py3.11, **no pip cache, no dependency install step at all, no `continue-on-error` keys (coe=0)**
- Root-cause masking in YAML: CoinGecko ADV step (L71–75) `python tools/coingecko_adv_fetcher.py --top 500 || echo "CoinGecko ADV refresh failed — gate will fail-open"` — failure explicitly swallowed, downstream liquidity gate fails open
- Scanner step (L79–87) has no coe/asserts; results display/commits via safe_push; summary prints `signals_found` but nothing asserts >0

## Evidence
- CSV: Q4, severity CLEAN_IN_WINDOW, **97 runs, 0.0% failure**, avg 1.4 min, verdict `SILENT_FAILURE`, note: green runs log `coingecko_adv_fetcher requests not installed - skip`, `Wrote 0 symbols`; liquidity gate runs on empty cache. Note truncated in CSV at 300 chars.
- YAML-side mechanism now verified locally (no install step + `|| echo` fail-open). Log-level `requests not installed` string is in the fetcher script, absent from this snapshot — **unverified this pass** (GitHub runs 403-probed 10:22Z, reset 10:44Z).

## Draft fix (zero-row asserts, silent set)
1. Add explicit install step (`pip install requests` + scanner deps) before ADV refresh; remove `|| echo ...fail-open` → `::error` + exit 1.
2. Zero-row assert: after fetcher, assert ADV cache symbol count > 0 (file exists, rows ≥1, fresh timestamp) else fail job.
3. Zero-row assert after scanner: `crypto_smart_picks.json` exists with `signals_found` present (allow 0 picks only with explicit `allow_empty` annotation, not silently).
