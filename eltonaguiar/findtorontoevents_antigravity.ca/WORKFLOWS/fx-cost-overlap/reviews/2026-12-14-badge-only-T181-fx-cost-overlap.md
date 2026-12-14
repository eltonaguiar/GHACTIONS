# badge-only T181 — fx-cost-overlap

- workflow file: `.github/workflows/fx-cost-overlap.yml` (id 427252326)
- run: 49303426043 (schedule), created 2026-12-14T14:00:06Z
- verdict: **GREEN_VERIFIED**

```
2026-12-14T14:12:09.8036339Z decision cost : 0.33379 bp
```

MEASURED_REPRESENTATIVE, decision cost 0.33379 bp; artifact reports/cost_measurement_forex/FOREX_COST_20261214_overlap.json blob 760d2bf5 (9,986 B) committed a9e61a2d and pushed attempt 1. KNOWN_OWNER_GAP: chained strategy re-run always CHAIN_FAILED - ModuleNotFoundError('tools.fx_meanrev_research') — module absent from origin/main (58513-file tree, 0 matching paths; 0 commits ever touched it), so strategy_verdict stays UNCHANGED_UNKNOWN; documented since 2026-11-23 (updates/2026-11-23-fx-cron-preflight.md; docs/edge_research/29_NEXT_STEPS_2026-11-23.md says do NOT restore without approval). The workflow's PYTHONPATH comment names the wrong cause (module missing, not shadowed). 0/10 fails.
