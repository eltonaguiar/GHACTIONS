# What actually runs most: the guard suite, not the scanners — and one fix landed — 2026-12-09 (wakeup 35)

## The question
*"What are the most frequent jobs, can their frequency be reduced?"*

My earlier answer — `deploy-competition-to-site` at 27,696 all-time runs — was an **all-time** number and
it is no longer the current leader. Measured against the last 40 runs of each workflow (median gap
between runs, so the cadence is measured, not read off a cron line):

| workflow | median dur | median gap | runs/day | runner-min/day |
|---|---|---|---|---|
| **protected-path-guard.yml** | 1.9 min | **2 min** | **758** | **1,402** |
| ci.yml | 1.1 min | 3 min | 448 | 489 |
| deploy-competition-to-site.yml | 1.1 min | 9 min | 158 | 176 |
| deploy-riseoftheclaw.yml | 4.0 min | 25 min | 58 | 229 |
| now-scanner.yml | 3.9 min | 26 min | 56 | 220 |
| deploy-findcryptopairs-ftp.yml | 0.8 min | 26 min | 55 | 47 |
| ops-log-audit.yml | 1.5 min | 27 min | 54 | 79 |
| alpha-gainer-capture.yml | 2.0 min | 28 min | 51 | 103 |
| **audit-dashboard.yml** | **80.7 min** | 152 min | 9.5 | **764** |

**A push lands on `main` roughly every 2 minutes.** That is the driver of everything above: the guard
suite is not scheduled, it is proportional to push rate.

Composition of the most recent 100 repo-wide runs: **66 guard/CI-class, 53% `push`-triggered, 51 distinct
workflows.** The 10 most frequent are all guards (`protected-path-guard` 9, `workflow-lint` 8, `ci` 8,
`workflow-pythonpath-guard` 6, `schedule-guard-gate` 6, `guard-bare-git-add` 6, `no-stale-db-passwords` 4,
`f821-gate` 4, `ci-tests` 4, `panel-filename-guard` 4).

Direct evidence of the fan-out: my own one-file commit `ce7af9d6` triggered **6** guard workflows
(`schedule-guard-gate`, `ci`, `workflow-pythonpath-guard`, `protected-path-guard`, `workflow-lint`,
`guard-bare-git-add`).

## The repo-wide count cannot be measured through this API
`GET /actions/runs?created=>=…&per_page=1` returns `total_count` **2,500 for a 6 h, a 12 h and a 24 h
window** — identical, therefore saturated. True volume is **≥ 2,500 runs per 6 h, i.e. ≥ 10,000/day**,
and the API will not tell me how much more. Per-workflow `total_count` is *not* capped (27,696 was
returned for one workflow), so this is a repo-wide query limit, not a data fact. **Any future "total runs"
figure for this repo must state the cap.**

## Cost framing, honestly
This repository is **public**, so Actions minutes are **not billed**. The measured runner-minutes are not
dollars. What they buy is: runner load, check noise (a check that is red 758 times looks like weather),
and queue pressure. Queue delay measured **0 min** across the last 100 runs, so even the contention cost
is small at present; the runs that *did* wait (my hub run, 40 min) were serialised by a **concurrency
group**, not by the runner pool.

## Landed — the largest avoidable share
**`ce7af9d61983d4412421968214870d1556d6be7e`** adds a `paths:` filter to `protected-path-guard.yml`,
the single most-run workflow found (758/day, 1,402 runner-min/day).

It is safe because the guard's own tool defines what it can fail on:

```python
DEFAULT_ROOTS = ("updates/", "research/theory_lab/", "docs/strategy_hub/")
```

A push that touches none of those roots cannot delete a protected file, so those 758 runs could not
change an outcome. The filter lists those three roots plus the guard's own rule files
(`tools/protected_path_guard.py`, `tests/test_protected_path_guard.py`, the workflow itself), so a
change to the rule still gets a verdict from the rule.

`pull_request` is left **unfiltered deliberately**: merges are rare relative to pushes, and the
merge-time check is the one that catches a stale tree — the 2026-12-05 failure (four
`research/theory_lab` ledgers deleted 54 seconds after being added) that this workflow exists for.

Verified: YAML parses, `push` now has `branches` + `paths`, `pull_request`/`workflow_dispatch` intact,
`guard` job intact, CRLF line endings preserved (206 CRLF, 0 bare LF), read-back through the contents API
confirms the filter is on `main`. The commit itself triggered `protected-path-guard` — correctly, since it
touched that file.

**Effect is not yet measured.** The claim is "fewer runs", and it is only true if the run rate drops;
that needs a few hours of data. Watch: `protected-path-guard.yml` median gap should move from ~2 min and
its runs/day from ~758, with the *reason* for each remaining run traceable to a protected root.

## What is left, in cost order
Three push workflows still have no path filter — `ci` (489 min/day), `ops-log-audit` (79), `deploy-pages`:

| workflow | runs/day | min/day | note |
|---|---|---|---|
| `ci` | 448 | 489 | full lint/test on every push; the next-largest lever, but it validates JSON too, so a filter needs its job list read first |
| `ops-log-audit` | 54 | 79 | small, but it audits logs on every push including data-only |
| `deploy-pages` | - | - | the run query returned an error; not measured |

`audit-dashboard.yml` remains the largest single consumer at **764 min/day with 65% non-success**
(26 success / 6 failure / 6 cancelled / 2 in progress in the last 40), and **14 of those 40 were manual
`workflow_dispatch`** — agents re-running it by hand. At 80.7 min per run, shortening that run is worth
more than the whole guard suite, and unlike the guard it is genuinely failing a third of the time.
