# Badge-only greens, batch F — adjudicated from the run logs (2026-12-11 03:00 EST)

Eight scheduled workflows the fleet snapshot carries as GREEN with no log evidence. Every row was
adjudicated by resolving the run id from that workflow's OWN `actions/workflows/<file>/runs` endpoint
(`branch=main`), then reading `gh run view --log` and quoting a timestamped runtime line. Source echoed
into the log (`print(`, `def `, `f"`, leading `#`, `sys.exit(`) was rejected, not quoted.

| workflow | run id | event | VERIFIED verdict | deciding runtime line |
|---|---|---|---|---|
| `ai-model-portfolios-daily` | 48667670019 | schedule | **RED** | `pymysql.err.OperationalError: (2013, 'Lost connection to MySQL server during query')` then `##[error]Process completed with exit code 1.` |
| `ai-tournament-price-tracker` | 48675209488 | schedule | GREEN_VERIFIED | `[ai-tournament] 3771 total picks, 3771 open` / `done. resolved=392 wins=207 wr=52.8%` / `Pushed f7fecb33b on index-only attempt 1` |
| `alpha-engine-daily-picks` | 48661436943 | schedule | GREEN_VERIFIED | `Picks generated: 19` / `=== Deploying picks to live site ===` / ` Live:      https://findtorontoevents.ca/findstocks/alpha/latest_picks.json` |
| `alpha-engine-etf` | 48730759029 | schedule | GREEN_VERIFIED | `[etf_spike] wrote .../active_picks_etf_draft.json — picks=12` / `[main aad4c21f] Add ETF picks from emitter [skip ci]` / `Pushed on attempt 2` |
| `alpha-equity-breakout` | 48667296339 | schedule | GREEN_VERIFIED | `Scanner finished: 0 new picks from 32 symbols` / `No new picks to commit` |
| `alpha-gainer-capture` | 48738857420 | schedule | GREEN_VERIFIED | `[GAINER CAPTURE] Total: 3 picks across 3 strategies` / `[main b71a378]` / `Pushed successfully on attempt 1` |
| `alpha-quant-stack` | 48741205261 | workflow_dispatch (post-fix) | GREEN_VERIFIED (was VACUOUS_NOOP) | `[quant-stack-gate] OK: scanner.py merges all 3 quant-stack strategies into the full-cycle strategy set` |
| `alpha-trend-catcher` | 48712238165 | schedule | **SILENT_FAILURE** | `[ema_stack_momentum_4h] SELL AVAX-USD @ 5.654 (conf=0.6, RR=1.55)` — then `Post job cleanup`; no save, no commit |

## 1. `ai-model-portfolios-daily`: the badge is a manual re-run over a failing schedule

Run `48667670019` (schedule, 2026-12-10T22:57:48Z) is a **failure**, and the run the badge reflects is
`48669995277` — a `workflow_dispatch` success 14 minutes later. The schedule path is broken:

```
23:00:34.1248452Z   File ".../tools/portfolios/run_daily.py", line 686, in main
23:00:34.1248452Z     run_portfolio(db, pf, picks, profiles, asof, allow_net, summary)
23:00:34.1249109Z   File ".../run_daily.py", line 584, in run_portfolio
23:00:34.1249670Z     log_event(db, pid, asof, "reject", sym,
23:00:34.1252259Z [run_daily] mode=APPLY asof=2026-12-10 models=46 picks=7099 net=True
23:00:34.1261832Z pymysql.err.OperationalError: (2013, 'Lost connection to MySQL server during query')
23:00:34.1269011Z pymysql.err.InterfaceError: (0, '')
23:00:34.2059097Z ##[error]Process completed with exit code 1.
```

Two defects, both in the error path rather than in MySQL:

* **The handler destroys the cause.** `main()`'s `except` block calls `db.rollback()` (line 690 → 171) on
  the connection that just died, which raises `InterfaceError (0, '')` from `rollback` and replaces the
  `OperationalError 2013` in the traceback.
* **No recovery for a transient error.** A single lost connection aborts an `APPLY` run mid-loop
  (`[run_daily] 123 portfolio(s) (0 newly seeded)` had already printed), so portfolios processed after the
  failure point get no marks for that day, and the next run cannot tell it missed them.

## 2. `alpha-trend-catcher` prints a live signal and throws it away

Scan mode is the only mode the schedule uses, yet the workflow's single commit step is gated:

```yaml
      - name: Commit results
        if: steps.mode.outputs.mode == 'backtest'
```

So run `48712238165` loaded 10 symbols, emitted `[ema_stack_momentum_4h] SELL AVAX-USD @ 5.654
(conf=0.6, RR=1.55)`, and ended. Nothing is persisted — not the signal, not a "0 signals" record. A
consumer cannot distinguish "no setup today" from "the scanner died", and the badge stays green either way.

## 3. `alpha-quant-stack` was a 48×/day no-op — fixed and verified this tick

Scan mode was an inline `python -c` that imported the registry, printed three names and exited:

```
07:40:37.4388906Z [QUANT STACK] 3 strategies registered:
07:40:37.4390499Z [QUANT STACK] Strategies are wired into scanner.py and run as part of full-cycle.
07:40:37.5332603Z No data changes to commit
```

Measured over the last 60 runs (all `schedule`, 2026-12-10T01:44Z → 2026-12-11T07:39Z): 48 runs/day,
**60/60 success**, duration median **64 s** (min 39 s, max 295 s) → **~51 runner-minutes/day** for zero
output. The strategies genuinely run, but from `alpha_engine/scanner.py` inside `dynamic-alpha-engine.yml`.

PR [#2114](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2114) (squash `b9956455`)
turns scan mode into a gate — registry contents, callability, and both `scanner.py` merge lines — and moves
the cron to `17 6 * * *`. Merged-sha run
[48741205261](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48741205261) is
success (72 s):

```
08:00:04.8416305Z [quant-stack-gate] 3 strategies registered: ['kama_atr_trend', 'kama_mean_reversion', 'kama_regime_adaptive']
08:00:04.8417351Z [quant-stack-gate] OK: scanner.py merges all 3 quant-stack strategies into the full-cycle strategy set
```

## 4. Zero picks is not automatically a defect — `alpha-equity-breakout` is fine

`Scanner finished: 0 new picks from 32 symbols` looks like `auto-retire-daily` ("Strategies evaluated: 0")
but is not: 32 symbols were fetched and evaluated, and the commit step then found nothing. The distinction
that matters for this batch is **evaluated-nothing** (vacuous) versus **evaluated-something-and-found-none**
(legitimate). Only the first is a verdict-changing defect.

## 5. Data gap noted, verdict unchanged: `ai-tournament-price-tracker`

The run is green on real work — 3,771 open picks, `resolved=392 wins=207 wr=52.8%`, leaderboard rebuilt,
`Pushed f7fecb33b`. But the same log carries **799** `[SKIP] <SYM> — price fetch failed all sources` events
across **32 distinct symbols**, including `BTCUSDT`, `ETHUSDT` and `BNBUSDT`. Those picks keep their previous
marks while the run reports success. Not a green-badge lie, but it is a silent data gap on majors and worth
its own ticket.

## Not done

* `alpha-trend-catcher` is diagnosed, not fixed — writing a scan-mode artifact means deciding the output
  contract (file path + schema), which is an owner decision, not a reviewer one.
* `ai-model-portfolios-daily` is diagnosed, not fixed — the fix is a `run_daily.py` change (report the
  original exception, reconnect or retry the transaction) that needs its own dispatched proof.
* Remaining badge-only backlog: 8 of the ~140 rows adjudicated; the next batch starts at `alpha-verify-predictions`.
