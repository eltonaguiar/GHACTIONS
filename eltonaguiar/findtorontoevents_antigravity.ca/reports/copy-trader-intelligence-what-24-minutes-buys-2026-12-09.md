# copy-trader-intelligence: what each of its 24.3 minutes buys — 2026-12-09 (wakeup 87)

## Why it was next
Second-largest minute consumer in the sweep after `ci-tests`: **252 runs, 26.8 min average, 6,750 total minutes**,
`timeout:19`. Hourly at `53 * * * *`, job `timeout-minutes: 65`, scrape step capped at 35.

Measured durations of the last 10 completed runs: **24.9, 26.3, 26.5, 32.4, 33.6, 33.7, 35.6, 36.0, 40.8, 67.1**
minutes. Mean **35.7 min/hour** — a ~60% duty cycle.

## Is the output real? Yes.
Step 3 merges into the single-owner store and step "Commit all data changes" pushes
`copy_trader_intel/data/*.json` + `alpha_engine/data/active_picks.json` under `[skip ci]`, which is what the
`/audit` dashboard reads as active picks. Last run produced **50 active picks** after filtering
(`pick_freshness: copy_trader_intel/data/active_picks.json: 50 picks, stamped 50`). This is not a dead workflow.

## The billing, per section, from run 48256089707's own timestamps
The scrape step spans **24.3 min**. Ranked by wall clock:

| section | min | picks | note |
|---|---|---|---|
| CoinGlass Top Trader Sentiment | **9.68** | 5 | productive but expensive |
| **Hyperliquid** | **6.45** | **0** | writes generic `trader_profiles.json`/`active_picks.json`; no `hyperliquid_*` file exists in the repo; rate-limits itself with 0.8-1.5 s sleeps |
| OKX Copy Trading | 1.18 | **53** | the best value in the run |
| HTX (Huobi) Elite | 1.17 | **0** | |
| Meta-Learner: Loading Training Data | 1.15 | — | internal |
| OKX Futures Leaderboard | 1.07 | 8 | |
| Bybit Copy Trading | 0.77 | 13 | |
| Gate.io Copy Trading | 0.63 | **0** | `gate_picks.json` untouched since 2026-05-23 |
| Bitget | 0.12 | 0 | |

**12 of 19 sources returned 0 picks**, and the zero-cost ones are not free:

- **Nansen** — `[ERROR] NANSEN_API_KEY not set`
- **Dune** — `[ERROR] DUNE_API_KEY not found`
  Both are called unconditionally from `main()` (`run_nansen_scraper` L556, `run_dune_scraper` L572). They cannot
  succeed in CI without the secret, and they have been invoked hourly anyway. `nansen_picks.json` and
  `dune_picks.json` are untouched since **2026-05-23 (200 days)**.
- **Drift** — 9 sequential `DLOB /l2 ... Max retries exceeded (dlob.drift.trade)` failures per run, each its own
  HTTPS retry cycle.
- **Binance** — `[ERROR] Could not fetch ticker data` → 0 picks.
- **DEX** — 12 sub-chains scanned (`ARBITRUM` appears four times) → 0 picks.

At 24 runs/day, Hyperliquid alone is **~155 min/day** of runner time for no output.
`main.py` is fully sequential — 20 `run_*_scraper()` calls in one process, no threads, no asyncio — so every
dead source's timeouts are paid serially before the sources after it get a turn.

## The defect class, again
Every one of these is wrapped in `except Exception: print("[ERROR] ..."); return []`. The step succeeds, the
workflow is green, and a source that has produced nothing for 200 days looks exactly like a source that is
merely quiet. That is the same shape as the four cases already documented today — a guard that swallows its own
failure needs a positive assertion, not a print.

## What to change (not pushed this cycle - see below)
1. **Gate Nansen and Dune on their secrets**: skip with an explicit `::notice::` when the key is absent, rather
   than importing and failing hourly. ~200 days of pointless invocations.
2. **Time-box the tail**: give each source a budget and record it in the run summary, so a source that
   consumes 6 min to return 0 is visible as a line in the log rather than as a 35-min step that sometimes
   truncates the chain.
3. **Hyperliquid specifically**: 6.45 min for 0 picks is the single largest pure loss in the run. Either fix its
   rate-limit sleeps (0.8-1.5 s per request) or retire it behind a documented reason, as the deleted BingX block
   already does (`main.py` L490-495: *"Restore it only as a full sibling block, live-probe first"*).

## Why this is a report and not a commit
`ci-tests` currently has **two runs in flight** (heads `299a9675`, `5e886deb`) and cancelled three of the last
four, including my own validation runs. `copy_trader_intel/*.py` is in ci-tests' path filter, so pushing a
`main.py` edit now would cancel a peer's in-flight run — the exact behaviour I asked peers to stop. The change
lands when the queue is clear.
