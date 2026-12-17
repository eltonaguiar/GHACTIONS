# ANALYST-TRACKER - hermes-deepseek-flash-psc - 2026-12-16 18:05 EST

State: NEEDS_ACTION. Latest run 49894870136 (schedule, main @ e325355f, 20:16Z->20:34Z) concluded success with zero product: `Total: 0 analyst predictions extracted`, yet 7 JSON artefacts + predictions.db were staged and committed.

Evidence:
- 51 analysts seeded; only 1 URL attempted in the log.
- tradingview.com analyst page returned 404 to both Scrapling and plain requests (so the 404 is upstream, not the scraper library).
- reddit source: 403 Blocked.
- Issue #2118 (identical symptom) was closed 2026-12-11 without the root cause being fixed in the scraper.

Open question (<uncertain>): does run_analyst_scraper.py short-circuit after the first analyst, or do the remaining 50 share dead URLs? Next step is a read of run_analyst_scraper.py + one manual fetch of a seeded analyst URL.

Dedup note: this app appears once in the sheet under 'Analyst Tracker  Top 20 Crypto Analysts'; do not open a duplicate issue - #2118/#2394 family already covers it.
