# Schedule delivery, measured — 3,619 runs/day asked, 97% delivered

**Measured 2026-12-09T21:05Z** against `eltonaguiar/findtorontoevents_antigravity.ca` `main`. Answers the recurring
question "what are the most frequent jobs, can their frequency be reduced?" with a number instead of an impression.

## Method

1. Every `WORKFLOWS/*/latest/workflow.yml` was parsed with comment lines stripped, `cron:` lines extracted, and
   each expression expanded minute×hour (dom/month/dow are `*` in all 346 cases that parse).
2. For the busiest workflows, run timestamps were **paginated** (up to 3 × 100) and the rate computed as
   `unique runs / span in days` — not `runs in the last 24h from one page`, which is capped.

## The ask

| | |
|---|---|
| Scheduled workflows with a parsable cron | **346** |
| Expected runs/day, all of them | **3,619** |
| Top 20 share | **897/day (25%)** |
| Biggest single cron | `meme-scanner-v2` **176/day** |
| Workflows at 48/day | **15** |
| Next biggest | `realtime-challenge` 96/day, `signal-engine` 49/day |

## The delivery

| workflow | ask/day | measured/day | delivered |
|---|---|---|---|
| meme-scanner-v2 | 176 | 156.3 (151 in 24h) | **89%** |
| realtime-challenge | 96 | 92.0 | **96%** |
| signal-engine | 49 | 49.2 | 100% |
| winner-pattern-scanner | 48 | 48.6 | 101% |
| sustained-gainer-scan | 48 | 48.6 | 101% |
| regime-terminal | 48 | 47.7 | 99% |
| quan-engine-live | 48 | 49.8 | 104% |
| polymarket-signals | 48 | 48.1 | 100% |
| ops-log-audit | 48 | 48.2 | 100% |
| now-scanner | 48 | 48.7 | 101% |
| momentum-catcher | 48 | 48.4 | 101% |
| deploy-riseoftheclaw | 48 | 48.9 | 102% |
| crypto-intraday-sim | 48 | 47.7 | 99% |
| cross-aggregator | 48 | 48.4 | 101% |
| claudes-test-portfolios | 48 | 49.1 (53 in 24h) | 102% |

**Top-20 total: 897 asked, 874 delivered — 97%.**

## Answer to the question

**Yes, frequency can be reduced, and the saving is proportional.** The earlier hypothesis that GitHub silently drops
roughly half of a busy cron is false: delivery runs 89–104% of ask. Cutting a 48/day workflow to 12/day removes 36
runs/day at essentially full effect.

The top 20 are the place to start: **25% of all scheduled runs sit in 20 workflows**, and fifteen of those are
identical 48/day crons. The question to ask each one is not "would fewer runs save minutes" (they would) but **"does
this workflow need a new answer 48 times a day"** — for a scanner whose inputs move on a daily bar, 48 runs produce 48
copies of one decision.

## Instrument rule (second instance today)

**A capped page is not a count.** `per_page=100` on a workflow running 151/day returns 100 runs spanning 16 hours;
reading that as "98 runs in 24h" produced a 56% delivery figure that was really a page size. Rate = unique runs ÷ span,
or paginate until the page is not full.
