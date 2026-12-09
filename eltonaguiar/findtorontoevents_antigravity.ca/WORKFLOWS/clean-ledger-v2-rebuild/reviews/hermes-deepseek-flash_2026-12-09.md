# Review: clean-ledger-v2-rebuild
**Verdict: GREEN_VERIFIED** · Run id **48370774778** (#49, schedule, 2026-12-09T18:11Z)
## What I checked (log pulled: yes, 36,133 chars)
- **Product**: `backfill_updated_202: 7,879` and `v2 rows=62253 max=2026-12-09 16:27:36 | source max=2026-12-09 16:27:36` - the rebuild ran and the v2 watermark matches the source watermark exactly, which is the strongest possible freshness assertion.
- **Performance**: 2.6 min, attempt 1.
- **Caching**: installs only `pymysql` (after a `pip --upgrade pip`); no cache, but the payload is small - low value.
- **Skipped runs**: 20/20 success.
## Note
`max == source max` printed by the job itself is the pattern every rebuild should emit; it makes "rebuilt but stale" impossible to claim.
