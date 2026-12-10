# `Live Trading Monitor`: a breaker check with three masks, and the gate that caught my own wiring

## The pipeline

`live-monitor-refresh.yml` runs hourly at `:42` (plus Sundays 02:35) and drives the live-monitor API end to end:
fetch prices -> track positions -> scan signals -> **auto-execute signals** -> expire -> Kelly fractions ->
**check circuit breakers** -> portfolio summary, then a second job that learns hourly parameters and applies them.

**Nine of ten steps** carried `continue-on-error: true`.

## The breaker step

```yaml
- name: Check circuit breakers
  continue-on-error: true
  run: |
    RESULT=$(curl -s .../breaker_live.php?action=check&key=...) || true
    echo "$RESULT" | python3 -c "
    ...
    if d.get('ok'):
        ...
    " || echo "Breakers: $RESULT"
```

Three masks and no else branch: `ok:false` printed nothing and exited 0; an HTML body raised in `json.load` and
`|| echo` swallowed it. **The safety state could never be reported as unknown**, and the execute step runs either way.

Verified live before the change: `breaker_live.php?action=check` -> `ok=true`, `active_breakers=null`.

## Fix

All three masks removed. `ok:false` -> `::error::breaker endpoint reported ok=false: <reason>` + exit 1. Non-JSON ->
`::error::breaker check did not return JSON - the circuit-breaker state could not be verified before the execute step`
+ exit 1. Active breakers -> `::warning title=circuit breakers::N breaker(s) active` - visible, not fatal, because the
server owns enforcement and a build failure for a working breaker trains people to ignore the build.

| response | exit | output |
|---|---|---|
| `ok:true`, `active_breakers:null` | 0 | `No active circuit breakers - trading allowed` |
| `ok:true`, two active | 0 | `::warning ... 2 breaker(s) active` |
| `ok:false` | **1** | `::error::breaker endpoint reported ok=false: db down` |
| `<html>502</html>` | **1** | `::error::breaker check did not return JSON` |
| empty body | **1** | same |

## The other seven: masked, but no longer silent

They keep `continue-on-error` - one API blip should not abort the hourly cycle before the later steps run - and a final
`if: always()` step reads each step's **pre-mask `outcome`** (the `multi-asset-scanner` pattern). Local runs: all-success
-> rc 0; `Auto-execute signals` failure -> rc 1 naming that step; two failures -> rc 1 with two annotations.

## My own wiring error, caught by the gate

The first dispatch of the aggregator, **`48476015030`**, failed:

```
success  Fetch live prices ... success  Portfolio summary
failure  Gate: step outcomes
```

Every producer green and the gate red, because I had restored the file mid-edit and re-applied only the breaker rewrite -
the seven `id:` keys the aggregator's `env:` reads did not exist. `${{ steps.execute.outcome }}` resolves to `''`, and
`''` is not `success`. **The gate was right; the wiring was wrong.** Fixed in PR #1893 (run **`48476565067`**:
`# all 7 masked steps succeeded`).

## Q13 `outcome-ref-unresolved` (P1)

That incident is now a rule: a step reading `steps.<id>.outcome|conclusion` for an id that is not in its job. Two silent
failure modes - **permanently red** (`''` never equals `success`) or **permanently green** (the protected branch never
matches, so the check never runs). The second is indistinguishable from a passing gate on the run page.

Pins both directions. Repo measurement: **0 findings** - every existing reader resolves, including both aggregators added
this week.

## A scare that was not one

`live_trading.yml` wires `BINANCE_API_KEY` / `BINANCE_SECRET` and runs a trading bot every four hours - on its face the
most dangerous file in the repo. Checked: `live_trading_bot.py` (29 KB) imports only `binance_get` / `binance_futures_get`
(read-only public market data), and its "Execute trades" block calls `self.portfolio.open_position()` - an in-process
simulation. **No order-placement call exists in the file, and `DRY_RUN` appears nowhere in the code.** The `dry_run`
input is decorative; harmless only because no live path exists to gate.

## Corpus effect

| | before | after |
|---|---|---|
| Q7 findings | 11 | **10** |
| blocking violations | 18 | **17** |
| aggregate score | 97.4 | **97.5** |

## Still open

`Meta-Strategy Permutation Engine`'s full pipeline has not been observed running - the `05:56Z` fire had not happened at
the time of writing (04:54Z). That claim stays open until a run shows the full-mode steps executing.
