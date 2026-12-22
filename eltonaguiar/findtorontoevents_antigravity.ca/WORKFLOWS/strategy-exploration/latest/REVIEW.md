# strategy-exploration — RED

**Verdict: RED**

**Run:** 50936082899 (schedule, created 2026-12-22T00:33:01Z, completed 2026-12-22T02:54:56Z, conclusion failure, head `7db24a631c`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22T11:26:00Z

## Cited log lines

```
explore	Run exploration	2026-12-22T02:54:08.9410333Z CANARY FAILED: 38 DRIFT + 0 NO_LEDGER rows do not reconcile with the hub's own ledger
explore	Run exploration	2026-12-22T02:54:08.9410861Z FAILED (exit 2)
explore	Run exploration	2026-12-22T02:54:13.0469758Z REGRESSION row=CR-08 symbol=BTCUSDT kind=symbol latest_exit 2026-12-08 -> 2026-11-24 (n 21 -> 217)
explore	Run exploration	2026-12-22T02:54:13.0471152Z data incident: 19 closed trade(s) lost, 0 re-dated backwards, 14 re-dated forwards (panel advanced), rows CR-08
explore	Run exploration	2026-12-22T02:54:13.0501935Z FAIL: 1 latest-exit regression(s) across 1 row(s) [CR-08] - a regen may not publish a shorter history (see docs/strategy_hub/panel_freshness.json)
explore	Run exploration	2026-12-22T02:54:13.3620162Z **RUN FAILED — panel freshness: a row's latest exit moved backwards. This regen must not be published as a fresh hub; see docs/strategy_hub/panel_freshness.json and the section above.**
explore	Run exploration	2026-12-22T02:54:13.4016020Z ##[error]Process completed with exit code 1.
explore	Freshness + anchor gates — refuse history rewrites and stale hubs	2026-12-22T02:54:17.5453258Z ALLOWED   REGRESSION row=CR-08 symbol=BTCUSDT kind=symbol latest_exit 2026-12-08 -> 2026-11-24 (n 21 -> 217)  # previous row was built from the truncated funding cache fixed 2026-12-18; the Vision archive ends with the last complete month, n 21 -> 217
explore	Freshness + anchor gates — refuse history rewrites and stale hubs	2026-12-22T02:54:17.5486147Z PASS: every row's latest exit is >= the previous regen's
explore	Freshness + anchor gates — refuse history rewrites and stale hubs	2026-12-22T02:54:13.4078113Z [36;1m    echo "Anchor gate PASS — hub is canonical"[0m
explore	Commit updates	2026-12-22T02:54:53.1634949Z Pushed 4f49c32bc on index-only attempt 1
```

## What this establishes

The run concludes failure on the panel-freshness regression for CR-08 BTCUSDT (19 closed trades lost) and on the hub-ledger DRIFT canary (38 DRIFT rows), yet the later allowlisted gate step passes and the commit step pushes `4f49c32bc` to main, so the failing run still publishes a hub (generated_at 2026-12-22T02:53:12.759272+00:00, 296 rows).
Prior PROVISIONAL_GREEN run: 50799403450 (2026-12-21T12:20:58Z success). Full evidence in `reviews/REVIEW-EVIDENCE-2026-12-22-strategy-exploration.md`.
