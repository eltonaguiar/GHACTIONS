# Review: PR #2211 — fix: migrate polymarket price history to Data API v2

- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2211
- **Head:** `f9260736510cc2555859fe37ae8d99fdefcee750` (base main `a24fa21a`)
- **Author:** eltonaguiar (owner). Created 2026-12-13T11:11Z. Reviewed 2026-12-13T11:35Z.

## Verdict
APPROVE the approach (correct v2 migration), NOT merge-ready — CI red on two checks.
Review-only; no merge action by reviewer.

## Change (1 file, alpha_engine/polymarket_signals.py, +27/-5)
`fetch_clob_price_history()` moves from the retired CLOB `/prices-history` (HTTP 410) to
Data API v2 `/prices-history` with `tokenId` + `bucketSeconds` params and the
`{data:[{timestamp,price}]}` payload, normalised to the internal `{t,p}` row shape.
Keeps a legacy `result.get("history")` fallback for stubs/tests, skips non-dict rows and
rows missing ts/price. Direction matches the documented Polymarket v2 migration.

## Checks (head f9260736) — 2 failing
- `coverage ratchet (gating)` FAILURE (2 annotations): the new normalisation branches
  (legacy fallback, non-dict skip, missing ts/price skip) are under-tested and drop
  coverage below the ratchet floor.
- `test (3.12, shard 3/3)` FAILURE (3 annotations): a stale test still expects the old
  CLOB endpoint/params/response shape (`{history:[...]}` / `market`/`fidelity`).
- All other checks green (guard, gate, PBO/CPCV/DSR, runs-for-real, other test shards, scans).

## Actionable items (for the author)
1. Update the stale test(s) to the v2 request params + `{data:[...]}` payload.
2. Add unit tests covering: legacy `history` fallback, non-dict row skip, missing
   ts/price skip — to restore the coverage ratchet.
No merge until both checks are green; this is the residual cause of `pm_momentum`
emitting 0 rows every alpha-engine cycle.
