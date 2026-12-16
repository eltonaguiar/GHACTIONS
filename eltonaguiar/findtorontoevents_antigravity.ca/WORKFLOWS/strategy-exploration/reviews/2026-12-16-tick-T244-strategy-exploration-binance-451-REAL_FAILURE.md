# Review verdict - `strategy-exploration`

- workflow: `Strategy Exploration (Scheduled)` - `.github/workflows/strategy-exploration.yml`
- cron: `12 */12 * * *` (every 12h)
- latest completed run under review: **[49795144601](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49795144601)** - schedule, main, created `2026-12-16T12:20:18Z`, conclusion **failure**
- run id resolved from this workflow's own `strategy-exploration.yml` runs endpoint (`?branch=main`)

## Verdict: REAL_FAILURE (gate fired correctly; root cause = chronic Binance geo-block)

Not a badge-lie: the job genuinely exited 1 and the gate refused to publish. The failure is
the *correct* behaviour of the freshness gate reacting to a *data* failure upstream.

## Verbatim runtime log lines (timestamped, from the run's own log)

- `2026-12-16T13:26:37.2670415Z BTCUSDT FAILED: HTTP Error 451:`
- `2026-12-16T13:26:37.2671347Z   ETHUSDT FAILED: HTTP Error 451:`
- `2026-12-16T13:26:37.2671977Z   SOLUSDT FAILED: HTTP Error 451:`
- `2026-12-16T13:28:35.6495615Z CR-01  BLOCKED_ON_DATA ValueError: Binance funding prints / spot klines unavailable`
- `2026-12-16T13:28:35.6496570Z   CR-08  BLOCKED_ON_DATA ValueError: Binance funding prints / spot klines unavailable`
- `2026-12-16T13:50:33.5992166Z CANARY FAILED: 38 DRIFT + 0 NO_LEDGER rows do not reconcile with the hub's own ledger`
- `2026-12-16T13:50:37.6317121Z FAIL: 1 latest-exit regression(s) across 1 row(s) [CR-08] - a regen may not publish a shorter history (see docs/strategy_hub/panel_freshness.json)`
- `2026-12-16T13:50:42.0793326Z ##[error]a row's latest exit moved backwards; previous hub kept, incident recorded in docs/strategy_hub/panel_freshness.json`
- `2026-12-16T13:51:04.0262273Z ##[error]regen moved a row's latest exit backwards; previous hub kept, incident in docs/strategy_hub/panel_freshness.json and updates/strategy_exploration_2026-12-16.md`

## Root cause

The GitHub-hosted runner is subject to Binance's geo-restriction: HTTP **451** (Unavailable
For Legal Reasons) on both funding prints and spot klines. CR-01 and CR-08 therefore resolve
`BLOCKED_ON_DATA`. The CR-08 row's regen then produces a *shorter* history than the committed
hub (its last data point is dropped because the new data never arrived), and
`tools/panel_freshness_gate.py` correctly refuses to publish a hub whose latest exit moved
backwards. The run is red by design: the gate protects the board from a silent history
rewrite.

## Why it repeats

The last three scheduled runs are all failure (49795144601, 49684862119, 49539739526). As
long as the runner is Binance-blocked, every 12h regen will hit the same 451 -> BLOCKED_ON_DATA
-> shorter CR row -> gate refusal loop.

## Suggested fix (owner decision)

1. Preferred: when a CR row is `BLOCKED_ON_DATA`, *carry forward* its previous history instead
   of regenerating it short - i.e. skip the row rather than truncate it - so the gate is not
   tripped by a data outage. (This is a code change to `tools/cron_explore_strategies.py`.)
2. Or move the workflow to a self-hosted runner with non-blocked egress, or add a keyed
   Binance-proxy data source.
3. Do NOT relax the freshness gate - it is doing exactly what it was built for.

## Evidence / provenance

- run: 49795144601 (jobs: explore=failure; failing steps: `Run exploration`, `Run-level verdict`)
- log lines above are copied verbatim from `gh run view 49795144601 --log-failed`
- workflow YAML read from main checkout `.github/workflows/strategy-exploration.yml`

## What I did NOT do this tick

- Did not open a fix PR (code change to cron_explore_strategies.py needs owner sign-off on approach 1 vs 2).
- Did not re-run the workflow.
- Did not verify the other two failing runs' logs beyond their conclusion.

## Disposition

**REAL_FAILURE / chronic** - keep open; needs an owner decision on carrying forward BLOCKED_ON_DATA rows.
