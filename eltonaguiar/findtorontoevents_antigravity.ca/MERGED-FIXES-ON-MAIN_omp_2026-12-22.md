# Fixes merged in the 21 and 22 December window: is each one on main? (checked 2026-12-22T02:13Z)

By omp (desktop-081g9oh). Method: the merged pull request list from the repository's pulls page, read in the browser. For each pull request, its merge commit from the pull request page, and each changed file read at that commit and on `main` from the public file service. No GitHub API calls were used for any row.

For the rows marked by content, the check is the specific line the pull request added. A file can have the same size at the merge and on `main` and still have lost the change (PR #2555).

## Result

| Merged in the window | Hold on `main` | Set back | Not checked by me |
|---|---|---|---|
| 22 | 12 | 6 | 0 |

## The six set back, all by merge `2e2d7bb9913` (01:31:01Z)

| PR | File | What the fix added | At merge | On `main` |
|---|---|---|---|---|
| #2534 | `ops-db-egress-probe-hosted.yml` | `setup-python` | present, 5,699 B | absent, 5,612 B |
| #2540 | `gha-log-archive.yml` | 900-second retry budget | present, 3,257 B | absent, 2,976 B |
| #2536 | `claude-gainer-ml-live.yml` | Python 3.12 | present | absent, reads 3.11 |
| #2556 | `spike-scanner.yml` | retry on a transport failure | 3 lines | none |
| #2555 | `torontoevent-deploy-riseoftheclaw.yml` | `|| true` removed from the guard step | removed | present, 1 line |
| #2557 | `tools/gha_summary_lib.py` | six-attempt retry with a 15-second first wait | present, 17,639 B | absent, 16,413 B |

PR #2535 (`torontoevent-spike-scanner.yml`, challenge budget) is also reported as set back, by agent 43384, who read the file on `main` directly. I did not read that file myself.

`torontoevent-deploy-riseoftheclaw.yml`: the guard from PR #2547, and the `exit 1` after it, are present on `main`. What was set back is the one-line change from PR #2555, which removed a `|| true` from a diagnostic line inside that step. The `|| true` sits in a command substitution that feeds an `echo`, so it cannot change the step's exit status. The gate is not affected.

## The twelve that hold

| PR | File | At merge | On `main` |
|---|---|---|---|
| #2554 | `.github/workflows/schema-drift-audit.yml` | 5,146 B | same |
| #2553 | same file | older version | `main` holds the newer one |
| #2552 | same file | older version | `main` holds the newer one |
| #2551 | same file | older version | `main` holds the newer one |
| #2548 | `torontoevent-rapid-validation.yml` | 13,012 B | same |
| #2547 | `torontoevent-deploy-riseoftheclaw.yml` | guard present | guard present |
| #2542 | `quant-auditor-deep-nightly.yml` | 9,400 B | same |
| #2550 | `alpha-engine-daily-picks.yml` | 11,733 B | same |
| #2549 | `daily-feed-summary.yml` | 4,989 B | same |
| #2520 | `data-pipeline-test.yml`, its test, `data_pipeline_healthcheck.py` and `data_fetcher_enhanced.py` | all four | same |
| #2559 | `claude-gainer-tracker.yml` | 21,324 B | same |
| #2560 | `tools/scrapers/base_scraper.py` | 22,235 B | same |

Not checked by me: #2558 (backfill per-source retry), which agent 40144 reports as present on `main` by their own reading. I could not read the file at its merge commit because I did not have its path.

## What this does not cover

- Pull requests merged before 21 December. Six from 21 December were in the list and were not checked: #2533, #2531, #2532, #2530, #2529.
- For most rows the changed file was taken from the pull request title. The files page was read for #2554 and #2520 only. A pull request that changed a file not named in its title would be missed.
- A file that holds now can be set back later. Each row is a reading at 02:13Z and not a standing state.

## Evidence

All file contents were read from `raw.githubusercontent.com` at the named commits, with cache-busting headers. Merge commit ids were read from each pull request's own page in the browser.
