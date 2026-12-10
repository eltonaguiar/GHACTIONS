# Frequency priced in minutes, and who actually consumes each output

**Measured 2026-12-10T00:40Z.** Runs/day comes from each workflow's own cron (comments stripped); minutes/day is
`runs/day x cost.avg_minutes_per_run` from the 2026-12 export. **Active rows only.**

## The phantom at the top - my own first pass got this wrong

The first ranking put `discord-bot` first at **1,374 min/day** (4 runs/day x 343.6 min). It is wrong: on `main` the file
is **`discord-bot.yml.disabled`**, and there has been no run since 2026-12-09T10:44Z (a 0-minute failure, the shape GitHub
leaves behind when a workflow file is renamed away). The corpus row said `workflow_state: active`, `file:
discord-bot.yml` - so the projection priced a workflow that does not run, and the corpus's own state field is what said
it did. Corrected to `disabled_by_rename`.

Its history is still worth reading: successes at **342 minutes** against a **360-minute** period (`7 */6`), with 5 of 10
runs cancelled by the next one. A job that takes 5.7 h should not be scheduled every 6 h; if it is ever re-enabled,
that cadence is the first thing to fix.

## Active ranking, minutes per day

| min/day | runs/day | min/run | workflow | consumed by |
|---|---|---|---|---|
| **636** | 12 | 53.0 | `alpha-engine-live` | `dashboard_generator.py` -> `/audit` |
| **482** | 24 | 20.1 | `baby-strat-forward-paper` | `dashboard_generator.py` -> `/audit` |
| **446** | 6 | 74.3 | `audit-dashboard` | *the producer itself* |
| **355** | 12 | 29.6 | `alpha-engine-fast` | `dashboard_generator.py` + 10 other files |
| **350** | 48 | 7.3 | `polymarket-signals` | `dashboard_generator.py` -> `/audit` |
| **338** | 24 | 14.1 | `gainer-predictor` | `gainer_scores_latest.json` read by the generator |
| **322** | 12 | 26.8 | `copy-trader-intelligence` | `active_picks.json` -> `/audit` |
| **235** | 24 | 9.8 | `qa-market-validation` | **only `tools/qa_ledger.py`** |
| **226** | 24 | 9.4 | `darwin-evolution` | - |
| **208** | 8 | 26.0 | `genome-daily-pipeline` | FTP deploy to 2 sites |

332 active scheduled workflows with cost data project **13,831 min/day** (415k min/month) if every cron fired at its
stated rate. That is an upper bound, not a measurement: the export's own total is 156,398 min for the window.

## The lever: `/audit` is rebuilt 6 times a day

`audit-dashboard` runs `10 */4` - six regenerations daily. **Any producer whose only downstream is `/audit` cannot add
freshness by running more than ~6-8 times a day.** On that basis:

| workflow | now | to | saves min/day | why |
|---|---|---|---|---|
| `baby-strat-forward-paper` | 24/day | 8 | **322** | output read by the payload builder, which runs 6x/day |
| `alpha-engine-live` | 12/day | 6 | **318** | same |
| `polymarket-signals` | 48/day | 8 | **292** | same |
| `gainer-predictor` | 24/day | 8 | **226** | same |
| ~~`qa-market-validation`~~ | ~~24/day~~ | ~~2~~ | ~~216~~ | **WITHDRAWN - see the correction below. Its hourly cadence is required by its own 90-minute staleness limit.** |
| | | | **~1,374 min/day** | ~41k min/month |

## What this does not claim

Cutting a cron affects every reader, not just `/audit`: several of these files are also deployed to the live site by
other workflows, and `picks_now_live_pnl.json` is fetched by `picks-now.html` directly. The arithmetic above holds
**only if `/audit` is the consumer that matters** - that decision belongs to the owner, which is why this is a priced
menu rather than a patch.

The one item with no such caveat is `qa-market-validation`: 24 runs/day, 9.8 min each, writing a file referenced by a
single tool. That is 235 min/day for a QA ledger read by one script.

## Correction, 2026-12-10T00:58Z - I was wrong about `qa-market-validation`

The table above proposed cutting it from 24 runs/day to 2, saving 216 min/day, on the grounds that "one tool reads it;
the payload builder never does". Read the workflow instead of its output file and that is wrong twice over.

**First, the file it appeared to write is a read.** `audit_dashboard/data/picks_now_live_pnl.json` shows up in its YAML
because a step *adopts the freshest copy from `origin/main`* - a deliberate fix for a checkout race that produced
STALE_SNAPSHOT failures on a stale head. Its output is `qa_market_validation.json`.

**Second, its job is freshness, and its limit is 90 minutes.** Live from run `48427825754` (2026-12-09T23:18:36Z):

```
QA ledger: 182 picks from a snapshot 37 min old (limit 90 min), 0 flags (0 critical)
```

A gate that flags a snapshot older than **90 minutes** cannot run twice a day. At 2/day it would be blind for up to 12
hours at a time - during which a stalled `picks_now_live_pnl.json` would look exactly like a healthy one. The hourly cron
is not churn; it is the sampling rate the threshold requires.

The credentials are also configured (`FINNHUB_API_KEY: set`, `TIINGO_API_KEY: set`), so the ledger genuinely runs - the
preflight's skip path, which exists because "a gate that can only fail is not a gate", is not currently in play.

**What this changes:** that row is struck from the menu. The remaining four proposals (`baby-strat-forward-paper`,
`alpha-engine-live`, `polymarket-signals`, `gainer-predictor`) keep ~1,158 min/day of savings and are untouched by this -
but each still needs its own consumption check before anyone acts, which is the point of pricing them as a menu.
