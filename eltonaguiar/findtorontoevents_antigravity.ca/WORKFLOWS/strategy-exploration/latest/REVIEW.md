# strategy-exploration — RED

- **Review:** 2026-12-16 04:15Z (automated fleet review, Hermes cron)
- **Run:** 49684862119 — failure — schedule on main — 2026-12-16T00:35:41Z
- **URL:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49684862119
- **Verdict:** RED — panel_freshness gate: a row's latest exit moved backwards (hub kept stale) + Binance 451 for CR-01/CR-08

**Cited log line (verbatim):**
```
##[error]a row's latest exit moved backwards; previous hub kept, incident recorded in docs/strategy_hub/panel_freshness.json
##[error]hub_canonical was not true, so the hub was excluded from this run's commit and the published board did not move; this run must not read as a clean regen
```

**Next run must show:** a run with hub_canonical true and no 'latest exit moved backwards' error (and crypto data not 451)
