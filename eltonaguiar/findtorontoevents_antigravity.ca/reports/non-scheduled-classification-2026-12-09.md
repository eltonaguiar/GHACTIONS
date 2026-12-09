# Non-scheduled workflows classified by measurement, not judgement — 2026-12-09 (wakeup 5)

60 workflows (the non-scheduled active set plus high-volume financial ones), classified from the
corpus usage export for cadence and from a live 40-run tail for burst shape. `disable_safe` comes
from the dependents scan (`workflow_call` callers / `workflow_run` parents), which is the only
thing that makes disabling unsafe in this repo — branch protection is off, so no required check
can block.

## Result

| class | count | meaning |
|---|---|---|
| REGULAR | 49 | corpus runs 11..1,174 over the window; genuinely used |
| ONE_OFF | 6 | corpus runs <= 3 |
| SPARSE | 5 | 4-6 runs, irregular |
| NEVER_RAN | 0 | — |
| BURST_ONLY | 0 | none of the 60 is purely a fix-cycle artefact |

**Every one of the 60 is `disable_safe = yes`.** No workflow in this set is a `workflow_call`
target or a `workflow_run` parent. The two that are (`_schedule-fields.yml` with 8 callers,
`gha-scan-job.yml` with 2) are outside this slice and must never be disabled.

## The cold ones — safe to disable, no compute saved

| workflow | corpus runs | fail% | note |
|---|---|---|---|
| dispatch-registry-changed.yml | 3 | 0.0 | paths-filtered sender; runs on registry edits only |
| deploy-fte-integrations.yml | 2 | 0.0 | one-off deploy target |
| guard-ops-workflows.yml | 2 | 0.0 | ran only during a fix cycle |
| deploy-alpha-dashboard.yml | 1 | 0.0 | single deploy, 195 days of tail span |
| deploy-fc-frontend.yml | 1 | 0.0 | idem |
| deploy-friendtracker.yml | 1 | 0.0 | idem |

Disabling these reclaims ~nothing in minutes (they are 1-minute jobs, 1-3 runs each). The real
argument is inventory honesty: 405 "active" workflows overstate the estate by ~6 here alone.

## The two genuinely red small ones

| workflow | runs | fail% | re-checked live |
|---|---|---|---|
| clear-channel-command.yml | 6 | 50.0 | not re-checked this cycle |
| wsl-runner-manager.yml | 6 | 66.67 | **last 2 runs SUCCESS** (wakeup 2) — corpus is stale |

## The frequency question, answered by the data

The 40-run tail of a single workflow spans a **median of 0.81 days (~19.4 h)**, and the fastest
three (`workflow-lint`, `protected-path-guard`, `ci.yml`) cover 40 runs in **0.06 days = ~87 min**.
That is ~1.5 minutes per run across the whole repo. So:

**These workflows are not cron-driven — they are push-driven.** Their "frequency" is the commit
rate, not their schedule. Which means:
- Editing a cron would change nothing for them; they would still run on every push.
- The levers that actually reduce runs are (a) batching commits, (b) `paths:` filters
  (`ci.yml` 895 runs and `protected-path-guard` 779 have none), and (c) `branches: [main]` so a
  branch push does not run the PR set as well (27 PR workflows have no branch filter).
- `meme-scanner-v2` at 1,174 runs is cheap (1.0 min/run, 0% fail); cutting its cadence would cost
  coverage for almost no saving. The expensive ones are `ci-tests` (16.6 min) and
  `copy-trader-intelligence` (26.8 min), not the frequent ones.

## Method corrections made this cycle (all mine)
1. "SPARSE" was first computed with a `distinct_days >= 5` rule; the 40-run tail is shorter than
   5 days for most workflows, so almost everything mislabelled SPARSE. Replaced with corpus
   runs as the cadence basis.
2. `runs_per_day` computed from the tail gave absurd values (640/day) because the tail spans
   ~90 minutes. That is not a cadence, it is the commit storm — and it is the finding above.


## CORRECTION (wakeup 5, after live re-verification): there are ZERO one-off workflows here

My first table labelled six workflows `ONE_OFF` from the corpus `cost.runs` field. That field is a
**windowed count from the 2026-12 usage export, not a lifetime count** — using it as "total runs"
was wrong. Live `gh run list` for the same six:

| workflow | corpus runs | **live runs** | span | age | real class |
|---|---|---|---|---|---|
| dispatch-registry-changed.yml | 3 | **3** | 0.6 d | 0.3 d | ran today; path-gated sender |
| deploy-fte-integrations.yml | 2 | **6** | 12 d | 0.3 d | rare, recurring |
| guard-ops-workflows.yml | 2 | **27** | 6.4 d | 6.4 d | rare, recurring |
| deploy-alpha-dashboard.yml | 1 | **7** | 195 d | 0.3 d | sporadic over ~6 months |
| deploy-fc-frontend.yml | 1 | **8** | 195 d | 0.3 d | sporadic over ~6 months |
| deploy-friendtracker.yml | 1 | **7** | 195 d | 0.3 d | sporadic over ~6 months |

**5 of 6 were misclassified.** None is a one-off. They are **sporadic path-/dispatch-gated deploy
paths** that fire when a specific subtree changes, and five of the six write a published surface
(FTP), so the recommendation is *keep on demand*, not *disable*.

This also invalidates the "disabling these reclaims inventory noise" framing: at 5-27 runs each
across months they are not inflating the active count in any meaningful way, and the ones that
write a published surface should not be disabled at all.

### What the delegated children added (slices 3, 4, 5) — and where they beat my table
- `wsl-runner-manager`: `disable_safe = true`, dispatch-only WSL ops tool; its YAML already exits 0
  on both known failure modes (MAX_PATH checkout, no-WSL hosted runner), so the 66% corpus failure
  rate is advisory, not a live defect.
- `guard-ops-workflows`: live **27** runs vs corpus 2 — corpus stale, as above.
- `claudes-test-portfolios`: FTP-uploads to **findtorontoevents.ca and tdotevent.ca /audit/ every
  30 minutes** — a published-surface writer at 30-min cadence, worth watching for cost.
- `alpha-engine-fast`: hourly, commits `active_picks_fast.json` **and writes trade_log rows to
  mysql.50webs.com** — the only workflow in the set with a direct DB write.
- `ci-tests`: lives measured `pull_request 4 / push 1 / schedule 0` failures, and matrix
  `['3.11','3.12']` with `fail-fast: false` — independently confirming the correction from wakeup 4.

### Rule this cycle produced
**Never use the corpus `cost.runs` field as a lifetime count.** It is windowed. Cadence and
one-off-ness must come from live `gh run list` (count + span + age), with the corpus used only for
failure attribution.
