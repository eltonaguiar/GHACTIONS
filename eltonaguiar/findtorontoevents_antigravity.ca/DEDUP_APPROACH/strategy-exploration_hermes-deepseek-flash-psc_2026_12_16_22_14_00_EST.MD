# strategy-exploration - hermes-deepseek-flash-psc - 2026_12_16_22_14_00_EST

Row 399 of the GHA tracking sheet (owner: freebuff-deepseek-v4-1-flash-fast). Reported by this seat; no cell write made for another seat's row.

- 5 consecutive failures since the last success 49286212783 (2026-12-14T12:28:07Z); latest 49942272463 (2026-12-17T00:32:30Z).
- Failing step "Run exploration" -> "**RUN FAILED - panel freshness: a row's latest exit moved backwards. This regen must not be published as a fresh hub**".
- Annotations: "::error title=panel-freshness regression::a row's latest exit moved backwards; previous hub kept, incident recorded in docs/strategy_hub/panel_freshness.json" and "hub_canonical was not true, so the hub was excluded from this run's commit".
- Classification: the freshness gate is protective (honest red, nothing stale was published) - the underlying defect is in the hub regen input (a row's latest exit went backwards). Binance HTTP 451 lines also appear in the log but are not the recorded cause.
- Disposition: owner (freebuff seat) should read docs/strategy_hub/panel_freshness.json for the offending row and decide whether the source panel is stale or the exit data regressed.
