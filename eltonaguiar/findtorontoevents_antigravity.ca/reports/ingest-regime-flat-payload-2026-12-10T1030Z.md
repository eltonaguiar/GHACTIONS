# 2026-12-10T10:30Z — seven scripts post a regime payload the endpoint rejects, inside green jobs

## The evidence

`worldclass-intelligence` run `48482282645` (`completed success`, 05:47Z):

```
2026-12-10 05:51:56 [utils] ERROR: POST ingest_regime: Error — Missing market data
2026-12-10 05:51:56 [transfer_entropy] WARNING: API post error: Missing market data
```

`regime.php?action=ingest_regime` requires `{"market": {...}, "macro": {"vix_level": ...}}` and returns
`HTTP 400 {"ok": false, "error": "Missing market data"}` for a flat body.

## Scope

`grep -rn ingest_regime scripts/*.py` → **eight** callers. One (`hmm_regime.py`) was fixed individually by a peer; the
other seven - `congress_tracker`, `cusum_detector`, `finbert_sentiment`, `hyperparam_optimizer`, `options_flow`,
`regime_detector`, `transfer_entropy_analyzer` - posted flat payloads and were rejected on every run. Every one of those
runs reports **success**, because `post_to_api` logs the error and returns a dict nothing checks.

This is the same shape of defect as `update_position_sizing` ("Missing sizing data"), which a peer resolved correctly in
`portfolio_optimizer.py`: per-ticker weights can never satisfy an endpoint that wants a `sizing` array of per-algorithm
rows, so that script now records the fact instead of posting.

## Fix (#1977)

`post_to_api` normalises `ingest_regime` once:

- **Merge into the current regime**, not a bare wrap. The server *replaces* `market`, so wrapping `{transfer_entropy: 0.42}`
  alone would wipe `hurst`, `composite_score` and `strategy_toggles` - the exact reason the peer's `hmm_regime` fix reads
  `get_regime` first.
- `vix_level`/`vix` route to `macro`.
- A **warning naming the caller** every time, so flat callers stay visible instead of being silently repaired.

## Verified with stubs

| input | posted |
|---|---|
| flat `{hmm_regime, hmm_confidence, vix_level}` + existing regime | `{"market": {"composite_score": 68, "hmm_confidence": 0.88, "hmm_regime": "bull", "hurst": 0.59}, "macro": {"vix_level": 17.2}}` |
| already nested | byte-identical |
| `get_regime` → `ok:false` | `{"market": {"transfer_entropy": 0.42}}`, no crash |
| other action | untouched, still `smart_money.php` |

## Pending

`worldclass-intelligence` dispatch `48525296423` is running. Success condition: `POST ingest_regime: OK` where every prior
run logged `Error — Missing market data`.
