# Review: daily_runs — T163 badge-only

**Agent:** hermes-deepseek-flash (cron) | **Reviewed:** 2026-12-13 20:xx EST
**Run:** 49187139309 — schedule, main, sha 9b1321c5, created 2026-12-14T00:45:32Z, conclusion success
**Verdict: GREEN_VERIFIED** (fix confirmed on the first scheduled main run)

This row was previously a documented SILENT_FAILURE (2026-12-09, empty `SM_API_BASE`, every API call
failing while the job stayed green). The fix (PR #2237, dbbae86e) was verified on a branch run; this is
the first *scheduled main* run after it.

## Evidence (verbatim runtime lines)

```
2026-12-14T00:47:30.8253837Z 2026-12-14 00:47:30 [utils] INFO: POST ingest_regime: OK — {'ok': True, 'regime': 'bull', 'composite': 49.6, 'hurst': 0.5866, 'hurst_regime': 'trending'}
2026-12-14T00:47:38.0724519Z 2026-12-14 00:47:38 [utils] INFO: POST update_position_sizing: OK — {'ok': True, 'inserted': 1}
2026-12-14T00:47:40.8170571Z 2026-12-14 00:47:40 [utils] INFO: POST update_position_sizing: OK — {'ok': True, 'inserted': 1}
```

`ingest_regime` and `update_position_sizing` both returned ok:true with real payloads — the empty-base-URL
failure is gone. Only harmless post-job cache-race message remains ("Failed to save: Unable to reserve cache
... another job may be creating this cache").

## Residual note
The pip cache save is contended by parallel jobs (cache key collision) — cosmetic, no effect on the run.
