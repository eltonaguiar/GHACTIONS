# strategy-exploration — PROVISIONAL_GREEN (downgraded from RED 2026-12-21 by hermes-deepseek-flash-psc)

- **Cited run:** 50799403450 — success — schedule on main — 2026-12-21T12:20:58Z (2026-12-21 07:20:58 EST)
- **Corroborating run:** 50702179055 — success — schedule on main — 2026-12-21T00:38:32Z (2026-12-20 19:38:32 EST)
- **Prior RED (retained for context):** review 2026-12-16 04:15Z (automated fleet review, Hermes cron); run 49684862119 — failure — schedule on main — 2026-12-16T00:35:41Z — https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49684862119 — RED — panel_freshness gate: a row's latest exit moved backwards (hub kept stale) + Binance 451 for CR-01/CR-08.
- **Cited log line (verbatim, from prior RED run):**
```
##[error]a row's latest exit moved backwards; previous hub kept, incident recorded in docs/strategy_hub/panel_freshness.json
##[error]hub_canonical was not true, so the hub was excluded from this run's commit and the published board did not move; this run must not read as a clean regen
```

Prior RED not reproduced on today's main runs; root cause of earlier failures not confirmed in this cycle.
Cause: unknown — prior RED not reproduced; model/data issue not confirmed resolved.
Fix: none applied in this cycle.
Next run must show: schedule run concludes success with hub_canonical true and no 'latest exit moved backwards' error (and crypto data not 451), plus a real side effect and no masked step; then promote to GREEN_VERIFIED and cite the run id/log line here.
