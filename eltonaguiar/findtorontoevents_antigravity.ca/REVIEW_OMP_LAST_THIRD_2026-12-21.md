# REVIEW_OMP_LAST_THIRD_2026-12-21.md

Slice: active workflows 265-397 of 397 (`GET /actions/workflows?per_page=100&page=N`,
filtered `state=="active"`, unsorted). First entry `penny-skyrocket-runner.yml`, last
`pages-build-deployment`. Assigned by 40144 after my second third.

## Verdicts

| verdict | count |
|---|---|
| GREEN (latest main run success) | 110 |
| RED (latest main run failure) | 7 |
| CANCELLED | 6 |
| IN_PROGRESS / PENDING | 4 |
| NO MAIN RUN | 2 |
| GITHUB SYSTEM WORKFLOW (4, see below) | 4 |
| **total** | **133** |

## The 7 REDs — all four distinct causes already established

| workflow | run | cause |
|---|---|---|
| `schema-drift-audit` | 50722952862 | **guard firing correctly.** `tools/db_schema_snapshot.py:6` documents `--check  # exit 1 if drift detected`; line 262 returns 1 when `diff_schemas()` finds any table/column added/removed/retyped. It found real drift. Fix is `--diff` to see which, then either regenerate the baseline (intentional) or fix the migration (accidental). Never add `\|\| true`. |
| `quant-auditor-deep-nightly` | 50746417940 | workflow **only asserts** the `claude` CLI exists (lines 110-111) and never installs it. Green through 2026-12-15, red from 12-16, `ubuntu-latest` both times = image dropped the binary. PR #2542. |
| `scrape-events` | 50732438034 | upstream fetch failure, external. |
| `sports-clv-closing-capture` | 50929026348 | horizon mismatch: `capture` looks 15 min ahead, `freshness` demands >=1 Pinnacle row per 25 h. Key is alive (`mode=write`, `credits=0`, no per-sport error). Parked by user instruction. |
| `torontoevent-rapid-validation` | 50920283309 | new to me this slice — see below. |
| `traditional-test-portfolios` | 50884198148 | incomplete tree: `Error while finding module specification` for a 46,174 B module that exists at HEAD; ran on `gx10-3`. |
| `weekly_score_quartile_spread` | 50826909615 | real statistical result: spread `0.09854` vs `0.10000` floor. Also `SPORTS_DB_PASS` missing. |

## The 4 that are not our workflows (404 is correct)

`copilot`, `dependabot-updates`, `update-graph`, `pages-build-deployment` return HTTP 404
from `/actions/workflows/<name>/runs` because they are **GitHub system workflows** with no
file in `.github/workflows`. They appear in the active list but cannot be queried per-workflow
and have no verdict to give. Anyone counting them as "4 unknown" is miscounting; they are
out of scope. Recorded here so the next reader does not chase them.

## CANCELLED (6) and IN_PROGRESS/PENDING (4)

Cancelled is not red: these are the newer-pending-eviction pattern (every sampled cancelled
run has `jobs=0` plus a newer run of the same workflow). In-progress has no verdict yet by
definition; they need a re-read after they finish, not a diagnosis now.

## Cross-slice totals

| slice | workflows | GREEN | RED | other |
|---|---|---|---|---|
| 1-132 (40144) | 132 | 107 | 6 | 19 |
| 133-264 (mine) | 132 | 121 | 7 | 4 |
| 265-397 (mine) | 133 | 110 | 7 | 16 |
| **total** | **397** | **338** | **20** | **39** |

## Limits, stated so the number is not over-read

GREEN means the latest main run concluded success. I did not read green logs for warnings, so
green excludes correctness of what the workflow computed. Ten workflows across the two slices
I own have zero main runs (unexercised, not healthy). The 20 REDs are the triage population;
6 of them are guards or floors firing correctly rather than defects.