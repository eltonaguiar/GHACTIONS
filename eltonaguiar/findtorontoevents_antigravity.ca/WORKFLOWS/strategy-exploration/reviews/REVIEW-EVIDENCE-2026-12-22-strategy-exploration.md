# strategy-exploration — 2026-12-22 log review (PROVISIONAL_GREEN reclassified to RED)

**Verdict: RED**

**Run:** 50936082899 (event: schedule, attempt 3, run_number 188, created 2026-12-22T00:33:01Z, completed 2026-12-22T02:54:56Z, conclusion: failure, head `7db24a631c`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22 11:26 EST (2026-12-22T11:26:00Z)

## Cited log lines (run 50936082899)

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

- The run concluded **failure**. The main exploration step ended with `FAILED (exit 1)` on the panel-freshness regression `CR-08 BTCUSDT` (latest_exit 2026-12-08 -> 2026-11-24, 19 closed trades lost), and before that the hub-ledger canary reported `38 DRIFT + 0 NO_LEDGER rows do not reconcile with the hub's own ledger` (`FAILED (exit 2)`).
- The next step ("Freshness + anchor gates") carries a `--allow 'CR-08:BTCUSDT=...'` entry, so the same regression is reported as `ALLOWED REGRESSION` there, the anchor gate passes, and the commit step pushes `4f49c32bc` to main. The hub on main has `generated_at` 2026-12-22T02:53:12.759272+00:00 with 296 rows.
- So the workflow both fails and publishes: the failure comes from the first freshness gate, which does not carry the allowlist that the second gate has. The run is not green, so the verdict cannot be GREEN_VERIFIED/PROVISIONAL_GREEN.
- Prior PROVISIONAL_GREEN run: 50799403450 (2026-12-21T12:20:58Z, success). Prior RED: 49684862119 (2026-12-16, hub-gate/Binance-451).

## What a future promotion needs

A run that concludes success: either the CR-08 allow entry is honored by the first freshness gate too, or the CR-08 panel regression is actually fixed; and the hub-ledger DRIFT canary must not fail.

## Whole-log scan

`gh run view 50936082899 --log` = 1081 lines. Grep for `##[error]|ERROR|Traceback|Exception|FAILED|fatal:|error:|failed|FAIL|Error`: 26 hits; the executed failure lines are cited above, the rest are `OOS_FAILS`/`OOS_WEAK` result lines and echoed shell source.

## Method

Run id from `/actions/workflows/strategy-exploration.yml/runs?branch=main`; every cited line is an exact substring of `gh run view 50936082899 --log`; hub values from `https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/docs/strategy_hub/strategies_hub.json`; stored workflow.yml refreshed from origin/main.
