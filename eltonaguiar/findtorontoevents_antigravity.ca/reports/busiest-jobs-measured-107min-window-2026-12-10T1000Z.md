# 2026-12-10T10:00Z — the busiest jobs are the guards, not the crons (107-minute window)

## Read the window, not a day

Called the API at 10:00Z and hit the page cap at **800 runs**, which covered **107 minutes** (`08:13:08Z` → `10:00Z`). The
table below is that window. On a repo committing this often, 107 minutes is enough to see the shape and not enough to quote
as a daily total - so anything extrapolated is labelled as such.

| workflow | runs | ok | fail | cancelled | minutes | min/run |
|---|---|---|---|---|---|---|
| Conflict Marker Check | 85 | 78 | 0 | 7 | 51 | 0.6 |
| Protected Path Guard | 52 | 52 | 0 | 0 | 69 | 1.3 |
| CI Tests | 40 | 18 | 9 | 9 | 276 | 6.9 |
| Workflow lint (actionlint) | 30 | 28 | 0 | 2 | 24 | 0.8 |
| Secret Scan (M-043) | 28 | 26 | 1 | 0 | 61 | 2.2 |
| Tribunal Runtime Gate | 28 | 28 | 0 | 0 | 25 | 0.9 |
| No stale DB passwords | 28 | 23 | 0 | 5 | 35 | 1.2 |
| F821 undefined names | 28 | 24 | 0 | 4 | 18 | 0.6 |
| CI | 27 | 27 | 0 | 0 | 33 | 1.2 |
| DB Password Leak Guard | 25 | 25 | 0 | 0 | 16 | 0.6 |
| Schedule Guard Gate | 19 | 19 | 0 | 0 | 15 | 0.8 |
| Workflow PYTHONPATH Guard | 19 | 17 | 0 | 2 | 14 | 0.7 |
| guard-bare-git-add | 19 | 18 | 0 | 1 | 12 | 0.7 |

800 runs / 1,717 wall-minutes in 107 minutes. The thirteen micro-guards account for ~361 runs and ~340 minutes of it;
**extrapolated** that is ~4.5k runner-minutes/day, against a corpus figure that attributes most waste to `ci-tests`.

## Why frequency here is not a cron problem

- Every one of those eleven guards already declares
  `concurrency: group: ${{ github.workflow }}-${{ github.ref }}`.
- Most already carry `paths:` filters, several added on 2026-12-09 with exactly this argument ("a PR that changes no
  Python file cannot change a Python-name check's verdict").
- The driver is **commit volume** - roughly 1,150 commits/day of automated data writes - not schedules. Throttling a cron
  would not touch these runs.

## Where a reduction was still available

`tribunal-runtime-gate.yml` had no path filter at all on `pull_request`, so every PR ran it, and each run **downloads a
26-34 MB live payload** before it can assert anything. 28 runs / 25 minutes in this 107-minute window.

Its verdict is a function of `tools/assert_tribunal_runs.py` plus `MODULE = "alpha_engine.audit3_tribunal"` and that
module's import closure. #1973 scopes the trigger to those paths and keeps `workflow_dispatch` unfiltered. Skipping is safe
because the active *protect main* ruleset requires no status checks - the same reasoning already recorded for
`no-stale-db-passwords` and `protected-path-guard`.

## What this changes about the corpus's own claims

The page's frequency note quotes "the busiest workflow is `meme-scanner-v2` at 176 expected runs/day". By measured volume
that is not close: `meme-scanner-v2` did not appear in the top 15 of this window at all, while `Conflict Marker Check` ran
85 times in 107 minutes. **A cron's declared rate is not a measure of load on a repo that commits every minute.** The
corpus should quote measured runs-per-window for load, and keep declared cron rate only for scheduling questions.
