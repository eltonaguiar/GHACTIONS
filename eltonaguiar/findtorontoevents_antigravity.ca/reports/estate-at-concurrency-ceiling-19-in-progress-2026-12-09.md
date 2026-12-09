# The estate is at its concurrency ceiling — 19 in progress, 5 queued — 2026-12-09 (wakeup 97)

## The measurement
At 09:55Z, repo-wide:

| state | count |
|---|---|
| **in_progress** | **19** |
| queued | 5 |

A public repository's hosted-runner concurrency limit is **20 jobs**. 19 running means every additional job
waits for a slot — and the queue is not short:

- `audit-dashboard` run `48269989336` (scheduled 09:22Z) has been **pending for 33 minutes** without starting.
- `copy-trader-intelligence`'s `53 * * * *` tick had not created its 09:53 run by 09:55 (normal GitHub cron
  jitter is 1-5 min; this is on top of a saturated queue).

## Why this is the structural answer to "can their frequency be reduced?"
Every hour this estate asks for roughly: `audit-dashboard` 98 min (measured), `copy-trader-intelligence` 35.7 min,
`mysql-trading-sync` ~4 min, `strategy-exploration` 37.6 min, plus ~380 other workflows of varying length. With
**20 concurrent slots**, an hour contains 1,200 slot-minutes. Two workflows alone (98 + 35.7) are 11% of that, and
the long tail does the rest.

The consequences are visible rather than theoretical:
- a scheduled hourly job can start up to half an hour late, so its output is already stale when it lands;
- the freshness gates then fire on *lateness*, not on a data defect (the `audit-dashboard` freshness tripwire is
  fail-hard at 3 h — a 33-min queue plus a 98-min run is 2.2 h of the 3 h budget before any work happens);
- and the 355 phantom runs from a bad branch (wakeup 94) each consumed a queue slot to fail at YAML parse.

So "reduce frequency" is not primarily about cost — it is about whether the schedule can be honoured at all.

## Two concrete levers, both needing an owner decision
1. **Longest-first scheduling.** `audit-dashboard` at 98 min on an hourly cron cannot fit its own period alongside
   its peers; at `max-parallel` saturation it needs either a longer interval, a shorter job, or a runner label that
   does not compete with the short jobs.
2. **Batch the short workflows.** ~55 workflows take under 1.1 min each inside `audit-dashboard`'s 61 steps; the
   same pattern exists across the estate. One job that runs N short scripts serially uses 1 slot instead of N.

Neither is a change I should make unilaterally: both alter what runs and when, which is the product surface.

## Also checked this cycle
**The `claude_ml_moderate_mut` duplicate does not exist in the committed payload.** `audit_dashboard/data/anti_overfit_audit.json`
at `main` has **87 strategies, `n_strategies_audited: 87`, zero duplicate names**. So the duplicate the post-merge
gate refuses is created **at runtime**, in the merge that builds the payload — not committed, and therefore not
reproducible from git. The gate is right to refuse rather than guess which row is authoritative.

That strategy also has form: `reports/deep_audit_high_wr_2026-06-04.md` records `claude_ml_moderate_mut` claiming
**avg +2129%**, corrected to **+4.98%** once one outlier was removed (`JUPUSDT` entry `$0.00024`). A strategy whose
claimed mean is 400× its cleaned mean is exactly the kind of row that should never be silently de-duplicated.
