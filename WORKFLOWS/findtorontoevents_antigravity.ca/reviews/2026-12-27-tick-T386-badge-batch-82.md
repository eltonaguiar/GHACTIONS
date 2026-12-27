# Tick T386 - badge batch 82

Run time: 2026-12-27 17:58 EST (2026-12-27 22:58Z)
Scope: 8 workflow rows, alphabetical continuation after `regime-detector` (batch 81). Every row was `active` in the live
registry (`GET /repos/.../actions/workflows/<file>` -> `state: active`). Rows without any scheduled run were not reviewed
(see the end).
Verdicts: 8 GREEN_VERIFIED (4 with warning findings), 0 MASKED_GREEN, 0 NO-OP GREEN.

Method: run id resolved from each workflow's own `gh run list --workflow <file> --branch main`; every log pulled with
`gh run view <id> --log` and only timestamped runtime lines quoted - echoed `run:` blocks, `[command]` lines, env
blocks, source lines and git-cleanup boilerplate rejected.

| workflow | run id | state | verdict |
|---|---|---|---|
| regime-terminal | 52182337056 | active | GREEN_VERIFIED |
| research-orchestrator | 51910054853 | active | GREEN_VERIFIED (warning findings: every P1 stage failed) |
| riseoftheclaw-weekly-backtest | 52052074562 | active | GREEN_VERIFIED |
| robust-edge-miner | 52110382283 | active | GREEN_VERIFIED (warning: 6 new cells) |
| rsi5070-forward-snapshot | 52076708194 | active | GREEN_VERIFIED (push on attempt 2) |
| schedule-guard-gate | 52147104021 | active | GREEN_VERIFIED (push-triggered row) |
| schema-drift-audit | 52052099294 | active | GREEN_VERIFIED |
| schema-drift-watchdog | 52090977861 | active | GREEN_VERIFIED (warning findings: stale baseline) |

Not reviewed, with reason:
- `resolver-step5-6-backfill` - only run on main is a `workflow_dispatch` from 2026-11-26; no scheduled run.
- `resolver-step7-apply` - no runs at all on main.
- `runner-smoke-test-linux` - dispatch-only runs (newest 2026-11-26); no scheduled run.

## regime-terminal - 52182337056 - GREEN_VERIFIED
- Latest run 2026-12-27T22:37Z, schedule, success. Scan ran, state committed, guards passed, pushed:
  - `2026-12-27T22:40:48.1055556Z   Scan started: 2026-12-27 22:39:34 UTC`
  - `2026-12-27T22:40:48.1226858Z   Markets scanned:  42`
  - `2026-12-27T22:40:48.7902672Z [main a2c28866] Regime Terminal scan: 2026-12-27 22:40 UTC [skip ci]`
  - `2026-12-27T22:40:48.7903200Z  4 files changed, 545 insertions(+), 545 deletions(-)`
  - `2026-12-27T22:40:57.9883303Z hub-vintage-guard: OK local hub 2026-12-27T16:42:59.071144+00:00 >= origin/main 2026-12-27T16:42:59.071144+00:00`
  - `2026-12-27T22:40:58.0605192Z source-reversion-guard: OK no protected source path is stale vs origin/main`
  - `2026-12-27T22:41:00.0011751Z Pushed successfully on attempt 1`

## research-orchestrator - 51910054853 - GREEN_VERIFIED (warning findings)
- Latest run 2026-12-26T06:35Z (weekly), schedule, success. The orchestrator did real work across 7 classes, committed
  and pushed, and uploaded a 9.48 MB artifact:
  - `2026-12-26T06:37:35.2152630Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/research_index.html - 502 runs across 7 classes`
  - `2026-12-26T06:37:35.8601699Z [main 8060355a] chore(research): weekly orchestrator refresh 2026-12-26 [skip ci]`
  - `2026-12-26T06:37:41.0695200Z    e7a32a2a5..fa1adb3b9  HEAD -> main`
  - `2026-12-26T06:37:41.0696614Z Pushed successfully on attempt 1`
  - `2026-12-26T06:37:45.0165630Z Artifact research-orchestrator-51910054853 successfully finalized. Artifact ID 17897815508`
- Warning finding - every P1 (literature) stage failed this run, and downstream phases silently reused May artifacts:
  - `2026-12-26T06:36:43.0151525Z fire_class_p1.py: error: argument --class: invalid choice: 'bond' (choose from commodity, crypto, equity, etf, futures)`
  - `2026-12-26T06:36:43.0201806Z ##[warning]P1 failed for bond`
  - `2026-12-26T06:36:51.8528996Z fire_class_p1.py: error: argument --class: invalid choice: 'forex' (choose from commodity, crypto, equity, etf, futures)`
  - `2026-12-26T06:36:59.9391777Z ##[warning]P1 failed for equity` (also crypto, etf, futures, commodity in the same run)
  - `2026-12-26T06:36:48.2992912Z P1: loaded 20 citations from research_bond_p1_20260511T185517Z (engines: cerebras, deepseek, inception)`
  - `2026-12-26T06:36:48.2998270Z P5: loaded 14 synthesis rows from research_bond_p5_20260511T192013Z (engines: cerebras, deepseek, xai, run_verdict=NO_EDGE)`
- `bond` and `forex` are not in `fire_class_p1.py`'s argparse choices, so their P1 can never run; the other classes also
  warned. The refresh therefore indexed new runs whose P1 inputs are from 2026-05-11. The warnings are honest (not
  masked), but the weekly research refresh is partly recycling stale literature.

## riseoftheclaw-weekly-backtest - 52052074562 - GREEN_VERIFIED
- Latest run 2026-12-27T03:41Z (weekly), schedule, success. Backtests ran per strategy and the results were saved and
  deployed to both hosts:
  - `2026-12-27T03:43:16.1878639Z   Backtesting  Funding Rate Arbitrage                   ...  392 trades  WR= 40.3%  PnL=$-2166.79  Sharpe=-0.02  [eliminated]`
  - `2026-12-27T03:43:17.6302511Z   Backtesting  Flash Crash Reversal                     ...  199 trades  WR= 55.8%  PnL=$+15250.75  Sharpe= 0.25  [promoted]`
  - `2026-12-27T03:43:18.4066667Z   Backtesting  Quality Minus Junk                       ...  453 trades  WR= 60.3%  PnL=$+21454.34  Sharpe= 0.27  [promoted]`
  - `2026-12-27T03:43:18.4496792Z   Backtesting  Golden Cross                             ...   78 trades  WR= 59.0%  PnL=$+4540.94  Sharpe= 0.27  [promoted]`
  - `2026-12-27T03:43:19.0312776Z Saved: data/backtest_rankings.json  data/backtest_detail.json`
  - `2026-12-27T03:43:19.7959051Z Deployed 2 files to findtorontoevents.ca`
  - `2026-12-27T03:43:22.2720103Z Deployed 2 files to ***` (second host masked by Actions)
- No warning annotation and no hidden skip; the deploy is evidenced on both targets.

## robust-edge-miner - 52110382283 - GREEN_VERIFIED (warning finding)
- Latest run 2026-12-27T12:44Z, schedule, success. The miner ran the full gate over 100 cells:
  - `2026-12-27T12:45:45.5188528Z cells_tested=100 cohort_n=4000 robust=6 known=[] new=6`
  - `2026-12-27T12:45:45.5207098Z ##[warning]6 NEW cell(s) passed the full gate (netPF>=1.2, bootCILB>=1.0, n>=40, both regimes): CRYPTO|SHORT|RSI30-50|VOLLOW, CRYPTO|SHORT|RSI30-50, CRYPTO|LONG|RSI>70|EU, CRYPTO|SHORT|RSI30-50|ASIA, CRYPTO|SHORT|RSI50-70|US, CRYPTO|SHORT|RSI30-50|VOLHIGH. GOOD NEWS - falsify (crash-catch/per-symbol/time-split) + forward-register + swarm-verify before any sizing.`
- The warning is the workflow's intended "new edge found" signal, not a failure. The 6 cells are all CRYPTO and 4 of 6
  are the RSI30-50 family - correlated, so the effective independent count is well below 6. They still need the stated
  falsification before sizing.

## rsi5070-forward-snapshot - 52076708194 - GREEN_VERIFIED (push on attempt 2)
- Latest run 2026-12-27T07:43Z, schedule, success. Snapshot computed, verified against promotion gates, committed, and
  pushed after one rebase:
  - `2026-12-27T07:46:49.0385841Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/crypto_rsi5070_us_forward_status.json: status=SHADOW_TRACKING n=454 net_ci_lb=0.8835`
  - `2026-12-27T07:46:49.0769101Z schema OK | n=454/150 | net_ci_lb=0.8835 | wr30=40.0`
  - `2026-12-27T07:47:31.9151086Z [main 96f0ec9b5c2] chore(rsi5070-snapshot): daily forward-test snapshot 2026-12-27 n=454/150 [skip ci]`
  - `2026-12-27T07:47:32.1141008Z  2 files changed, 18 insertions(+), 18 deletions(-)`
  - `2026-12-27T07:47:32.1142327Z  ! [rejected]                HEAD -> main (fetch first)`
  - `2026-12-27T07:47:33.1222845Z Rebased onto origin/main - retrying push immediately`
  - `2026-12-27T07:47:34.7793234Z    7fd4292039c..6e24bd92d1c  HEAD -> main`
  - `2026-12-27T07:47:34.7797323Z Pushed successfully on attempt 2`
- The rejection is not the verdict; the terminal line is attempt 2 success. The row's strategy verdict is honest:
  SHADOW_TRACKING, net CI-LB 0.8835 below the 1.15 promotion bar, never sized.

## schedule-guard-gate - 52147104021 - GREEN_VERIFIED (push-triggered row)
- Latest run 2026-12-27T17:44Z, event `push` (not schedule), success. Both the lint and the invariant tests ran:
  - `2026-12-27T17:45:59.7266781Z schedule guards: 436 workflows scanned, 20 event.schedule guards, 20 outputs-form guards (20 parsed-field comparisons in text, 0 unknown schedule-output fields, 1 other job-output comparisons), 0 findings`
  - `2026-12-27T17:46:00.7925271Z 38 passed in 0.70s`
- Real work, but note the row is kept green by pushes, not by a schedule; a quiet week would leave the badge stale
  rather than red.

## schema-drift-audit - 52052099294 - GREEN_VERIFIED
- Latest run 2026-12-27T03:41Z, schedule, success. Live schema fetched and compared:
  - `2026-12-27T03:42:52.4309671Z Fetching current schema for 'ejaguiar1_stocks' ...`
  - `2026-12-27T03:42:52.4310437Z No schema drift detected.`
- The check is meaningful (it connected to the live DB and compared), but "no drift" here contradicts the watchdog's
  output below.

## schema-drift-watchdog - 52090977861 - GREEN_VERIFIED (warning findings)
- Latest run 2026-12-27T09:53Z, schedule, success. Against `schemas/baseline_2026-05-31.json` on the same DB
  (`DB_NAME: ejaguiar1_stocks`) it emitted 18 runtime `SCHEMA_DRIFT_ADDED` warnings (8 on `at_signal_outcomes`,
  9 on `trading_picks`, 1 on `at_raw_picks`), e.g.:
  - `2026-12-27T09:54:29.773Z ##[warning]SCHEMA_DRIFT_ADDED at_raw_picks.reverse_split_affected (type=tinyint)`
  - `2026-12-27T09:54:29.774Z ##[warning]SCHEMA_DRIFT_ADDED at_signal_outcomes.intrabar_status (type=varchar)`
  - `2026-12-27T09:54:29.776Z ##[warning]SCHEMA_DRIFT_ADDED trading_picks.volatility_atr (type=decimal)`
  - `2026-12-27T09:54:29.777Z ##[warning]SCHEMA_DRIFT_ADDED trading_picks.execution_slippage_pct (type=decimal)`
  - `2026-12-27T09:54:29.7771734Z OK: no breaking schema drift`
- (A 19th match containing `SCHEMA_DRIFT_ADDED` is the echoed source line `print(f'::warning::SCHEMA_DRIFT_ADDED {c}')`,
  rejected per rule 1 - the runtime count is 18.)
- Warning findings:
  - `Using baseline: schemas/baseline_2026-05-31.json` - the baseline is ~7 months old, so every intentional column
    added since then re-warns every day.
  - Same DB, same day, opposite headline: `schema-drift-audit` says `No schema drift detected.` while the watchdog
    lists 18 added columns. At least one of the two comparison sources is not what it claims to be; a reader of either
    row alone would get a wrong picture of the schema.

Summary of findings worth a follow-up (no issue opened this tick):
1. research-orchestrator: P1 unreachable for bond/forex and failing elsewhere; downstream consumes 2026-05-11 P1 data.
2. schema-drift-audit vs schema-drift-watchdog disagree on the same database; watchdog baseline is from 2026-05-31.
3. robust-edge-miner's 6 new cells are 4/6 one RSI30-50 family - needs independent falsification before sizing.
