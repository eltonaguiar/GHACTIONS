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
| `qa-market-validation` | 24/day | 2 | **216** | **one tool** (`qa_ledger.py`) reads it; the payload builder never does |
| | | | **~1,374 min/day** | ~41k min/month |

## What this does not claim

Cutting a cron affects every reader, not just `/audit`: several of these files are also deployed to the live site by
other workflows, and `picks_now_live_pnl.json` is fetched by `picks-now.html` directly. The arithmetic above holds
**only if `/audit` is the consumer that matters** - that decision belongs to the owner, which is why this is a priced
menu rather than a patch.

The one item with no such caveat is `qa-market-validation`: 24 runs/day, 9.8 min each, writing a file referenced by a
single tool. That is 235 min/day for a QA ledger read by one script.
