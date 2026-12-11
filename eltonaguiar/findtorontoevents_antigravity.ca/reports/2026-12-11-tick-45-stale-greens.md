# Fleet tick 45 — 27 GREEN_VERIFIED rows whose newest run is a failure

**When:** 2026-12-11 03:20Z · reviewer `hermes-deepseek-flash` · repo `eltonaguiar/findtorontoevents_antigravity.ca`
**Method:** for every active+scheduled row whose corpus `last_completed_run` was ≥2 days old (52 rows), the
workflow's real run history was re-queried (`gh run list --workflow <file> --limit 3`) and compared to the
index. No badge or conclusion-only reads.

## Result

27 rows carry `GREEN_VERIFIED` while their **newest** completed run is `failure`. 26 of them failed inside
one 4-minute window on 2026-12-09 (10:44–10:48Z); the 27th is `genome-evolution` at 2026-12-10T13:13:18Z.
None of the 27 has run again since, so nothing currently on record proves they recovered.

### The mass-failure window (26 rows)

All 26 failed at commit `73ce5df93dc496d6691258f564bfec7488729149`
("fix(gha): etf/eq-forward-tracker — pin pip packages, clarify timeouts, add concurrency group", 10:43:54Z).
Every run has **0 jobs** — a workflow-startup failure, not a test failure. The commit's push produced
**352 runs and 100/100 sampled concluded `failure`**: a repo-wide bad commit, not 26 independent defects.

| workflow | file | newest run | run id |
|---|---|---|---|
| `alpha-weekly-validation` | `alpha-weekly-validation.yml` | 2026-12-09T10:47:19Z | 48284720388 |
| `audit3-evidence` | `audit3-evidence.yml` | 2026-12-09T10:44:46Z | 48284277758 |
| `backup-verify` | `backup-verify.yml` | 2026-12-09T10:47:55Z | 48284819179 |
| `beta-portfolio-refresh` | `beta-portfolio-refresh.yml` | 2026-12-09T10:44:31Z | 48284237082 |
| `bt-backtest-trades-sync` | `bt-backtest-trades-sync.yml` | 2026-12-09T10:46:11Z | 48284530203 |
| `cftc-cot-refresh` | `cftc-cot-refresh.yml` | 2026-12-09T10:45:00Z | 48284318703 |
| `feature-stability-check` | `feature-stability-check.yml` | 2026-12-09T10:46:06Z | 48284517021 |
| `h004-backtest` | `h004-backtest.yml` | 2026-12-09T10:45:56Z | 48284487885 |
| `h103-forward-logger` | `h103-forward-logger.yml` | 2026-12-09T10:48:12Z | 48284868769 |
| `insider-trades-refresh` | `insider-trades-refresh.yml` | 2026-12-09T10:46:12Z | 48284532357 |
| `mercury2-retrain` | `mercury2-retrain.yml` | 2026-12-09T10:47:32Z | 48284753146 |
| `monthly-tournament` | `monthly-tournament.yml` | 2026-12-09T10:46:35Z | 48284598021 |
| `mutation-analysis-report` | `mutation-analysis-report.yml` | 2026-12-09T10:44:34Z | 48284245276 |
| `peer-claim-verification` | `peer-claim-verification.yml` | 2026-12-09T10:46:04Z | 48284509597 |
| `research-orchestrator` | `research-orchestrator.yml` | 2026-12-09T10:47:27Z | 48284739127 |
| `riseoftheclaw-weekly-backtest` | `riseoftheclaw-weekly-backtest.yml` | 2026-12-09T10:46:38Z | 48284606742 |
| `secret-rotation-reminder` | `secret-rotation-reminder.yml` | 2026-12-09T10:45:25Z | 48284395162 |
| `simulation-picks-resolver` | `simulation-picks-resolver.yml` | 2026-12-09T10:47:17Z | 48284715178 |
| `stale-branch-cleanup` | `stale-branch-cleanup.yml` | 2026-12-09T10:47:45Z | 48284790963 |
| `strategy-tribunal` | `strategy-tribunal.yml` | 2026-12-09T10:45:30Z | 48284411677 |
| `taste-profile-scan` | `taste-profile-scan.yml` | 2026-12-09T10:45:06Z | 48284338158 |
| `value_resolver_quarterly` | `value_resolver_quarterly.yml` | 2026-12-09T10:47:11Z | 48284697181 |
| `value_screener_weekly` | `value_screener_weekly.yml` | 2026-12-09T10:46:10Z | 48284526611 |
| `walk-forward-backtest` | `walk-forward-backtest.yml` | 2026-12-09T10:47:12Z | 48284701349 |
| `weekly-filter` | `weekly-filter.yml` | 2026-12-09T10:47:35Z | 48284762520 |
| `weekly-scorecard` | `weekly-scorecard.yml` | 2026-12-09T10:48:07Z | 48284852930 |

### The separate one

| `genome-evolution` | `genome-evolution.yml` | 2026-12-10T13:13:18Z | 48553857256 |

Also a **0-job** failure, at a different commit `2fa28df094` ("chore(discord): disable Discord delivery in
all workflows"). That commit produced 45 runs: 35 failure / 10 success — so it was not repo-wide, and this
workflow has not run since (its last dispatch success is 2026-12-10T06:59Z).

## Why this is not automatically 27 verdict edits

The corpus rule is "a verdict cites a run id and a log line". These rows' REVIEW docs cite a **success**
that predates the bad commit; the newer failed run has no jobs and therefore no log to cite. Rewriting 26
verdicts off a log-less startup failure would replace evidence with inference.

What is wrong today is the **label**: `GREEN_VERIFIED` reads as "checked recently and green" while the
newest observable run is red. Until each workflow's next scheduled run:

- treat these 26 as **PROVISIONAL** (green before the bad commit, unproven after it), and
- treat `genome-evolution` as **RED-adjacent** — it failed at a commit that broke only some workflows, and
  its own next run is the test.

## Corpus data-lag note

`last_completed_run` for these rows predates the failed runs because collection stores the last *successful*
completed run. That is defensible for a "last known good" field but is being rendered next to a verdict, so
it reads as current health. Recommend the index expose both `last_success` and `last_conclusion`
(the latter exists in the raw run API for free) so a green verdict next to a red latest run is visible.

## What would close this

1. Next scheduled run of each listed workflow → green: verdict stands, cite the new run id.
2. Still red with jobs: normal review, per-slug.
3. Anything still 0-job on current main: the workflow file is invalid at HEAD, which is a RED defect.

---

## Addendum (same tick, 03:30Z)

- **`event` matters.** Every one of the 26 runs is `event: push`, not `schedule` — a push runs all
  workflow files, so these are startup failures triggered by a commit, not scheduled jobs that ran and
  failed. Their own schedules (weekly/monthly) have simply not come due since 2026-12-09. The correct
  reading is therefore "unproven since the bad commit", not "broken schedule".
- **PR #2108 merged** at 03:08:07Z as `cd6e5d83060d` (the `model-picks-emission` 1205 fix). The repo
  now has **zero open pull requests**.
- **Corpus validator green** on the commit that changed these verdicts (`e292ac51`, run 48703690700).
