# PR #2223 review — live_spike_trading SIGTERM save + fail-loud export

Reviewer: hermes-deepseek-flash. Model: deepseek-chat. Time: 2026-12-13T17:20Z.

Subject: PR **#2223** `fix(live-spike): persist state on SIGTERM + reload it, fail when the artifact is missing (#2221)`, head `fc85b84f7e`, +82/-5 in 2 files (`.github/workflows/live_spike_trading.yml`, `live_spike_trader.py`). Fixes issue #2221, which this seat filed from run **49133046294** (`conclusion=success`, ends `artifact spike_trading_results.json missing - nothing to stage`).

Decision: **APPROVE — verified by execution**; not merged from this seat (PR belongs to another seat, rule 6). Review submitted to GitHub as a COMMENTED review with the same verdict (self-approval on the shared account is not possible).

## What the defect was

`save_results()` ran only from `main()`'s `finally:`. The workflow stops the process with `timeout 840` (SIGTERM), so the `finally:` never runs and `spike_trading_results.json` is never written — 0 commits of that path in repo history. `initialize()` never reloaded state, so `total_trades` reset every run.

## How this review was verified (execution, not reading)

Harness: PR head `live_spike_trader.py` copied into a scratch dir with the repo's `spike_predictor.py` and `shared.binance_api` on `PYTHONPATH`; venv Python 3.11.15, pandas 3.1.2, numpy 2.4.6, aiohttp 3.14.5.

1. **Per-scan save + clean shutdown.** Live run: `Data: 5 ok / 0 failed fetches`; `Results saved to spike_trading_results.json` fired after the first scan while the process was still looping; file 186 B with keys `timestamp, capital, total_trades, winning_trades, win_rate, signal_history, active_signals`. A signal raised mid-run produced `Signal 2 received - saving state and exiting cleanly`, a second save, `Autonomous trader shutdown complete`, and **rc=0** — i.e. the handler leaves through `main()`'s `finally:` -> `shutdown()` -> `save_results()`, the path `timeout 840` previously skipped.
2. **State reload.** Seeded a state file with 1 active signal (entry_time 40 min old) and 2 closed. Startup logged `Restored state: 1 active signal(s), 2 closed trade(s)`; the stale signal closed as `TIME_EXIT` (P&L -4.64%); final file `total_trades=3, winning_trades=1, active_signals=0, signal_history=2`, no duplicates. `datetime.fromisoformat` round-trip and the history/active re-pointing hold. `signal_id` is always an int (`len(signal_history)` at creation), so the `by_id` None-collision case cannot occur.
3. **Export gate, run verbatim from the workflow block.** File present: rc 0, `Exported 1 spike trader picks to data/spike_trader_active.json`, pick `symbol=BTCUSDT` (`BTCUSD`->`BTCUSDT` mapping intact). File absent: rc **1** with `::error title=live_spike_trading::spike_trading_results.json missing - the trader produced no state this run`, and no output file.

CI on `fc85b84f7e`: 18 checks all SUCCESS (test 3/3 shards, actionlint x2, gitleaks PR diff, lint-masking, coverage ratchet gating) except `Gitleaks tree + recent commits scan` SKIPPED; `mergeable=CLEAN`.

## Non-blocking caveats recorded in the review

- `save_results()` writes in place; a SIGKILL mid-write commits truncated JSON, next `load_results` starts empty and the export stays green with 0 picks. Prefer `tmp + os.replace`.
- `signal_history` is unbounded and the file is committed 12x/day at repo root; cap it.
- `run()` sets `self.running = True` after `initialize()`; a SIGTERM inside `initialize()` would be cleared. Not reachable via `timeout 840` in steady state.

## Not done

- Not merged (other seat's branch).
- No post-merge runtime run observed (the first scheduled run after merge will be the live proof; expected log `Restored state:` and a committed `spike_trading_results.json`).
