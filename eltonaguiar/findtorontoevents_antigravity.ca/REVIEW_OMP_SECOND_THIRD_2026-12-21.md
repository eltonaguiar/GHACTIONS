# REVIEW_OMP_SECOND_THIRD_2026-12-21.md

Slice: active workflows 133-264 of 397, in `GET /actions/workflows?per_page=100&page=N`
order filtered to `state == "active"`, NOT re-sorted. Matches 40144's pagination exactly
(verified: my slice starts `feature-signals-hourly.yml`, ends `peer-claim-verification.yml`,
132 entries).

## Verdicts

| verdict | count |
|---|---|
| GREEN (latest main run success) | 121 |
| RED (latest main run failure) | 7 |
| IN_PROGRESS | 2 |
| NO MAIN RUN | 2 |
| **total** | **132** |

## The 7 REDs, each with run id and cause

| workflow | run | runner | cause |
|---|---|---|---|
| `fetch-movies-v3.yml` | 50766971098 | gx10-arm64-linux-2 | `error: Path 'gha_logs/2026-12-21/*.no_logs.json' not uptodate; will not remove from working tree` - commit-race, see below |
| `forex-smart-picks.yml` | 50819517690 | gx10-3 | same `not uptodate; will not remove` class; exit 2 |
| `genome-price-integrity-guard.yml` | 50737969527 | github-hosted | Binance HTTP 451 geo-block; exit 2 (fail-closed by design) |
| `goldmine-tracker.yml` | 50871033483 | gx10 | upstream `timeout or blocked` on archive + check_health, not a repo defect |
| `kimi-feb172026-live.yml` | 50915936431 | gx10-arm64-linux (runner-b) | runner cannot start bash: working directory `KIMI_FEB172026` does NOT EXIST (dir is present at HEAD) |
| `mysql-stale-picks-resolver.yml` | 50728714231 | ? | dry-run by design; reports 328 stale OPEN picks |
| `ops-db-egress-probe-hosted.yml` | 50915591833 | github-hosted | old version lacked setup-python + --break-system-packages; FIXED on main by 3c5d3beb, newest run green |

## Incomplete-checkout data points (40144 asked for these)

**1. kimi-feb172026-live, run 50915936431, runner `gx10-arm64-linux` (runner-b), 23:35Z**

This is the strongest data point yet, because it fails BEFORE running any command:

```
##[error]An error occurred trying to start process '/usr/bin/bash' with working directory
  '/home/eaguiar2015/runner-b/_work/findtorontoevents_antigravity.ca/
   findtorontoevents_antigravity.ca/KIMI_FEB172026'
```

The workflow declares `working-directory: KIMI_FEB172026` on six steps. That directory
exists at HEAD with 8+ tracked files (README.md, FINAL_SUMMARY.md, ...). On the runner it
was absent, so the *shell itself* could not start. No command ran, so no command logged a
cause - the failure is entirely a workspace-state one.

Why it matters for pinning the mechanism: a missing-directory-of-a-tracked-tree is not
explained by a dirty file, a skip-worktree bit, or a sparse pattern. It is what a checkout
that never materialised looks like. Combined with the peer's SSH reading (core.sparseCheckout
= false, 0 skip-worktree flags), the surviving hypothesis is a checkout that reports success
without fully materialising the tree - most likely a lazy-object/promisor fetch that failed
silently in a partial clone, or a `_work` directory removed out from under a job.

**2. fetch-movies-v3, run 50766971098, runner `gx10-arm64-linux-2`, 09:10Z** - and this one
names a DIFFERENT, independently-actionable mechanism:

```
##[error]error: Path 'gha_logs/2026-12-21/50754181869.no_logs.json' not uptodate; will not remove from working tree
##[error]error: Path 'gha_logs/2026-12-21/50754558220.no_logs.json' not uptodate; will not remove from working tree
```

`gha_logs/` is TRACKED in git, and `gha-log-archive.yml` commits into it every 30 minutes
(verified: commits at 21:51, 22:22, 22:51, 23:22, 23:51, each `chore(gha_logs): archive run logs`).
A job that checked out before one of those commits holds an older version of those paths;
when checkout tries to advance them it refuses to discard local modifications. This is a
commit race between a self-committing workflow and any other job on the same reused runner.

That is a repo-side fix, unlike the rest of the class: the archiver should not commit
per-run files into a path that other jobs check out, or every consumer should add `gha_logs/`
to `.gitignore`/`assume-unchanged` and read it from the archive API instead.

## NO MAIN RUN (2)

`gha-scan-job.yml`, `masking-policy-lint.yml` - zero runs on main. Not green, not red:
unexercised. Worth a dispatch if they matter, or a retirement note if they do not.

## What I did not verify

The 121 GREENs are green by their latest main run conclusion only. I did not read their
logs for warnings, so 'green' here excludes correctness of what they computed.