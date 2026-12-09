# Frequency can be cut by 72% of runs and ~31% of minutes - here is which crons to cut

**Measured 2026-12-09T22:20Z** from the 346 scheduled workflows' own `cron:` lines (comments stripped) joined to
`meta.json.cost`. Answers the standing question: *what are the most frequent jobs, can their frequency be reduced?*

## The concentration

| | |
|---|---|
| workflows with a parsable cron | **346** |
| expected runs/day, all of them | **3,484** |
| workflows asking **>= 24 runs/day** | **78** |
| ... their share of runs | **2,508/day (72%)** |
| ... their cost in the export window | **55,120 min** |

**Seventy-eight workflows are 72% of all scheduled runs.**

## The busiest, and what they cost

| workflow | ask/day | minutes (window) | runs | min/run | verdict |
|---|---|---|---|---|---|
| `meme-scanner-v2` | **176** | 1,205 | 1,174 | 1.0 | **SILENT_FAILURE** |
| `realtime-challenge` | 96 | 747 | 711 | 1.1 | GREEN_VERIFIED |
| `polymarket-signals` | 48 | **2,768** | 380 | **7.3** | GREEN_VERIFIED |
| `deploy-riseoftheclaw` | 48 | 1,693 | 393 | 4.3 | GREEN_VERIFIED |
| `now-scanner` | 48 | 1,588 | 378 | 4.2 | GREEN_VERIFIED |
| `signal-engine` | 48 | 1,376 | 388 | 3.5 | GREEN_VERIFIED |
| `cross-aggregator` | 48 | 1,344 | 379 | 3.5 | GREEN_VERIFIED |
| `regime-terminal` | 48 | 1,248 | 389 | 3.2 | GREEN_VERIFIED |
| `quan-engine-live` | 48 | 1,182 | 384 | 3.1 | GREEN_VERIFIED |
| `ops-log-audit` | 48 | 1,130 | 376 | 3.0 | GREEN_VERIFIED |

**The busiest workflow in the repository is also a silent failure.** `meme-scanner-v2` asks for 176 runs/day while its own
stats print `Data Freshness: CRITICAL` and it exits 0 — so the single largest block of scheduled work is a scanner that
reports its data is stale and cannot fail.

## The saving

Capping each of the 78 at **6 runs/day** (enough for a 4-hourly cadence on a daily-bar input):

**~44,084 minutes, i.e. 30.6% of all scheduled minutes.**

## Caveats, because the number is an upper bound

* `cost.minutes` is from the **2026-12 usage export** window; `ask/day` is computed from today's cron lines. The two are
  snapshots of different moments - crons have been changing today (`tv-paper-tpsl-watchdog` cut to hourly,
  `crypto-winner-scan` to 4/day). The total moved from 3,619/day (20:30Z) to **3,484/day (22:20Z)** for exactly that reason.
* The saving assumes minutes scale linearly with runs. Per-run fixed overhead (checkout, pip install) makes the true
  saving *more* than proportional on short jobs and less on long ones; 44k is the linear estimate.
* This says nothing about whether 6/day is the right cadence for each workflow. It says the **volume is concentrated
  enough that a cadence review on 78 workflows touches 72% of the runs**, which is where any effort should start.

## The concrete proposal

For each of the 78, ask one question: **does this workflow's input change more than 6 times a day?**

* A scanner reading 4h or 1d bars: no. 6/day is already 4x the information.
* A watchdog reading a live position table: yes, hourly is defensible.
* `meme-scanner-v2` at 176/day: its own log says the data is CRITICAL - cutting to hourly would reduce 176 runs to 24 and
  change nothing about what a stale feed can report.

The **14** workflows at exactly 48/day — generated from the parse, not typed — are `alpha-gainer-capture`,
`alpha-quant-stack`, `claudes-test-portfolios`, `cross-aggregator`, `crypto-intraday-sim`, `deploy-riseoftheclaw`,
`momentum-catcher`, `now-scanner`, `ops-log-audit`, `polymarket-signals`, `quan-engine-live`, `regime-terminal`,
`sustained-gainer-scan`, `winner-pattern-scanner`. `signal-engine` sits just above them at **49/day**
(`39,9 * * * *`). They are the same decision repeated fourteen times and should be decided together, not one at a time.

---

## CORRECTION 22:25Z - two names in my 48/day list were wrong, one of them invented

I closed the proposal with "the **15** identical 48/day scanners" and listed fifteen slugs from memory rather than from the
parse. Re-run against the stored YAML, the answer is **14**, and my list contained two errors:

* **`sustained-momentum` does not exist.** It is not in `INDEX.json`, and no slug in the corpus contains that name. I wrote
  a plausible-looking workflow name into a published list.
* **`signal-engine` is 49/day, not 48** (`39,9 * * * *`). It belongs in the >=24 bucket, which is where the saving is
  counted, but not in the "identical 48/day" group.
* I **omitted `alpha-gainer-capture`**, which is genuinely 48/day.

**The correct 14 at exactly 48/day:**

```
alpha-gainer-capture      claudes-test-portfolios   cross-aggregator
crypto-intraday-sim       deploy-riseoftheclaw      momentum-catcher
now-scanner               ops-log-audit             polymarket-signals
quan-engine-live          regime-terminal           sustained-gainer-scan
winner-pattern-scanner    alpha-quant-stack
```

The saving figure is unaffected: it is computed from the parsed per-day rate for every workflow at >= 24/day (78 of them),
not from this list. What was wrong was a hand-written enumeration beside a machine-computed number - the exact defect this
corpus exists to catch, committed by me in the same document that reports it.

**Rule for me, from this:** a list published next to a measured count must be generated from the same data in the same run,
or it should not be a list. Prose gets names wrong; the parse does not.
