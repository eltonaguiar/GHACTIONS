# Correcting my own zombie screen: 214 was a parser bug, the real answer is 1

**Measured 2026-12-10T13:44–13:47Z**, then both API budgets ran dry (token core 0/5,000 until 13:48:07Z; the per-IP bucket
returned `403 rate limit exceeded` on the last call).

## The bug I had just written

My cron parser counted only the minute and hour fields, ignoring **day-of-month** and **day-of-week**. So:

| cron | true cadence | my parser |
|---|---|---|
| `34 6 15 * *` (15th monthly) | **0.032/day** | 1/day |
| `6 9 1 * *` (1st monthly) | **0.032/day** | 1/day |
| `59 11 * * 1` (Mondays) | **0.143/day** | 1/day |

Screen "active scheduled workflows >2 cycles overdue": **214 flagged with the broken parser, 6 with the corrected one** — a
**35× overstatement**, and every one of the top entries was a monthly or weekly workflow being scored as daily.

## The 6 survivors, verified against live runs

| workflow | corpus flag | live truth |
|---|---|---|
| `scrape-events` | 32.6h old | ran **8.6h ago**, schedule, **success** |
| `ml-feedback-retrain` | 25.2h | ran **1.2h ago**, schedule, **success** |
| `adaptive-trust-tuner` | 25.2h | ran **1.2h ago**, schedule, **success** |
| `robust-edge-miner` | 24.9h | ran **0.9h ago**, schedule, **success** |
| `honest-kill-switch` | 24.8h | ran **0.8h ago**, schedule, **success** |
| **`discord-heartbeat`** | 37.0h | **genuinely dead — see below** |

Five of six were **stale corpus data**, not defects. That is the same failure mode as the frequency-census correction: the
stored snapshot lags reality, and a screen built on it invents problems.

## The one real finding: `discord-heartbeat`

| | |
|---|---|
| completed `event=schedule` runs | **1,199** |
| `event=push` runs | **1** — the 2026-12-09T10:45:18Z burst failure |
| last scheduled run | **2026-12-09T00:35:34Z, success** |
| cron | 4-hourly (6/day) |
| silent for | **~37h ⇒ ~9 missed firings** |

**Not repo-wide, not quota, not rate limiting** — five scheduled workflows fired within 0.0–1.3h of the same moment
(`meme-scanner-v2` 0.1h, `now-scanner` 0.0h, `cross-aggregator` 0.1h, `tv-paper-tpsl-watchdog` 0.4h, `audit-dashboard` 1.3h).
It is specific to this workflow, whose corpus verdict is currently **BY_DESIGN** — wrong for a workflow with a live 4-hourly
cron.

The remedy is already written down in this repo for the same class: `backup-verify.yml` carries a 2026-12-09 note —
*"GitHub recorded 0 schedule-event runs for this workflow despite this cron being present and workflow state=active… This
touch is intentional: merging a change to this file should re-register the workflow schedule."* Same fix to try here: touch
the file, then confirm a schedule run appears every 4h.

## What I could not finish

- the file path for `discord-heartbeat` (the raw fetch 404'd, so the workflow's path differs from its filename) — the API
  listing call that would resolve it was the one that hit the per-IP limit;
- archiving the 5 cited-run logs for the defect-row gate (needs the authenticated bucket);
- pushing the staged `strategy-performance-no-regression` fix.

## Note on this iteration's evidence quality

Five of six screens were false positives and one was real. Both of this session's screens built on stored data produced
mostly false positives (this one, and the 48/day tier). **Live verification is not optional for a staleness claim** — the
corpus's own archive cannot tell "did not run" from "we did not look".
