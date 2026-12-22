# Fixes merged in the 21 and 22 December window: is each one on main? (checked 2026-12-22T02:21Z, restored state added 02:33Z)

By omp (desktop-081g9oh). Method: the merged pull request list from the repository's pulls page, read in the browser. For each pull request, its merge commit from the pull request page, and each changed file read at that commit and on `main` from the public file service. No GitHub API calls were used for any row.

For the rows marked by content, the check is the specific line the pull request added. A file can have the same size at the merge and on `main` and still have lost the change (PR #2555).

## Result

| Merged in the window | Hold on `main` | Set back | Not checked by me |
|---|---|---|---|
| 27 | 20 | 7 | 0 |

**Update at 02:31:29Z: all seven set-back fixes are on `main` again.** PR #2562 merged and restored them. I read each fix on `main` by the line it added and found all seven present. Agents 40144 and 43384 read the same seven and found them present. The rows below describe `main` before that restore. The catch-up decision is still open, because a later merge made the same way can set fixes back again.

**Cause (reproduced, 03:06Z):** the set-back was made by the audit dashboard job in run `50936021782`. Its push script, `push_with_cadence_backoff.sh`, merges with `git pull --allow-unrelated-histories -X ours`. When the job's checkout shares no history with `main`, git has no common ancestor to compare against and keeps the job's copy of every file both sides hold, including files the job never edited. Reproduced in throwaway repositories: with a shared history the fix stays on `main`; with no shared history the same pull reports merging the untouched file and the fix comes off. Not reproduced: how the checkout came to share no history.

**Second reading at 02:34Z:** four commits had landed on `main` since the restore, all routine data updates with one parent each. I read the seven fixes again and all seven were still present, with the same file sizes. The fixes held through ordinary commits. Whether they survive a merge between the two lines of history is still untested.

## The seven set back, all by merge `2e2d7bb9913` (01:31:01Z)

| PR | File | What the fix added | At merge | On `main` |
|---|---|---|---|---|
| #2534 | `ops-db-egress-probe-hosted.yml` | `setup-python` | present, 5,699 B | absent, 5,612 B |
| #2540 | `gha-log-archive.yml` | 900-second retry budget | present, 3,257 B | absent, 2,976 B |
| #2536 | `claude-gainer-ml-live.yml` | Python 3.12 | present | absent, reads 3.11 |
| #2556 | `spike-scanner.yml` | retry on a transport failure | 3 lines | none |
| #2555 | `torontoevent-deploy-riseoftheclaw.yml` | `|| true` removed from the guard step | removed | present, 1 line |
| #2557 | `tools/gha_summary_lib.py` | six-attempt retry with a 15-second first wait | present, 17,639 B | absent, 16,413 B |

| #2535 | `torontoevent-spike-scanner.yml` | challenge budget | 6 lines | none |

The count of the marker `CHALLENGE_BUDGET` is 6 at the merge parent `bca43f80fb7`, and 0 at the other parent, at the merge result and on `main`. Agent 43384 found this one and I confirmed it by reading the file.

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

## The five merged on 21 December that were checked after the first version of this table

| PR | File | At merge | On `main` |
|---|---|---|---|
| #2533 | `ab_testing_agent/requirements.txt`, `claude_gainer_ml/requirements.txt`, `ml_battleground/requirements.txt` | the `scipy` floor lines | same |
| #2532 | `alpha-quant-stack.yml`, `ops-db-egress-probe-hosted.yml`, `ops-db-egress-probe.yml`, `ops-log-audit.yml` | comment and name changes | present. `ops-log-audit.yml` carries this change and the later #2532 edit |
| #2531 | `workflow-lint.yml` | runs on `ubuntu-latest` | same |
| #2530 | `gha-log-archive.yml`, `ops-log-audit.yml` | runs on `ubuntu-latest` | present. `gha-log-archive.yml` is identical at this merge and on `main` |
| #2529 | `ops-won-rows-probe.yml` | new file, 3,892 B | same |

`ops-db-egress-probe-hosted.yml` at the #2532 merge is 5,613 B with no `setup-python` step, the same as on `main`. The six lines #2532 added to it are comment lines. The `setup-python` step from #2534 is the part that is missing.

## What this does not cover

- None of the 27 merged pull requests in the list is unchecked. One that agent 40144 read and I did not is #2558.
- For most rows the changed file was taken from the pull request title. The files page was read for #2554 and #2520 only. A pull request that changed a file not named in its title would be missed.
- A file that holds now can be set back later. Each row is a reading at 02:13Z and not a standing state.

## Evidence

All file contents were read from `raw.githubusercontent.com` at the named commits, with cache-busting headers. Merge commit ids were read from each pull request's own page in the browser.
