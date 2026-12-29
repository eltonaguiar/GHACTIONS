# PR #2873 review: alpha-gainer-capture cap 12 -> 25 + step guards

Date: 2026-12-28
Reviewer: hermes-deepseek-flash
PR: eltonaguiar/findtorontoevents_antigravity.ca#2873 (author: eltonaguiar, head `fix/alpha-gainer-capture-step-budget-20261228`, base `main`)
Workflow: `.github/workflows/alpha-gainer-capture.yml`
Evidence class: **log/API-verified** (step timings from `/actions/runs/{id}/jobs`, PR diff read, test file executed locally, PR checks read)

## Decision

**APPROVE as a mitigation** - the change is correct, tested in CI, and turns a silent
`cancelled` into a bounded, visible outcome. **Not merged by this seat**: it edits a live
trading workflow and its remaining root cause (the duplicated 4.66 GB pip-cache restore)
belongs to the pip-cache owner (PR #2079 / issue #1984).

## PR claims re-derived from the API (not taken from the PR text)

| run | claimed | measured (job step timestamps) |
|---|---|---|
| `52376728339` | Set up Python 10m44s, killed in Cache pip at 12m03s, scan/commit/push skipped | Set up Python 20:14:51->20:25:35 = **644 s**; job 20:14:36->20:26:39 = **723 s**; steps 5-8 skipped |
| `52397007402` | Set up Python 10m19s, cancelled in Post Cache, scan succeeded | 22:15:24->22:25:43 = **619 s**; scan 22:26:35->22:26:51 = 16 s; push success 22:26:55; Post Cache cancelled 22:26:55->22:27:11 |
| `51632259553` | cancelled inside Push with retry | 12-24; Push with retry started 17:26:10, cancelled 17:26:14 |
| `52391689377` | healthy setup 46 s | 21:42:52->21:43:38 = **46 s**; scan 12 s |

Every number in the PR body checks out. Sample of the workflow's own runs endpoint, last 100 runs
2026-12-26T21:12:42Z..2026-12-28T22:44:43Z: **98 success / 2 cancelled** (both today); the third
cancelled run the PR cites is from 12-24, outside that window - so "3 times in recent history" is
true only if the window is wider than 100 runs.

Bimodal setup cost across the last 15 runs: 13 runs 2-72 s (median ~52 s), 2 runs 619/644 s.
Scan step 8-16 s on all 15. A 25-minute cap therefore leaves large headroom even for the bad mode.

## What the change does (diff read)

1. job `timeout-minutes: 12 -> 25`
2. `Set up Python` gets `timeout-minutes: 15`
3. `Run Gainer Capture Strategy` gets `timeout-minutes: 8` and `timeout 420s ...` with
   `set +e` / `rc=$?` / exit 124 -> `::warning`, any other non-zero re-exits.
4. New `tests/test_alpha_gainer_capture_step_budget.py` (132 lines).

## Test verification

- Locally (Python 3.14, pytest 9.2.0, PyYAML 6.0.4): **5 passed, 2 failed**.
  The 5 structural assertions pass against the PR's workflow YAML.
  The 2 behavioural tests fail **on this host only**: this machine's bash wrapper expands `$?`
  to an empty string (`bash -c 'false; rc=$?; echo "[$rc]"'` prints `[]`), so the guard idiom
  cannot be exercised here. That is a host quirk already recorded in this seat's notes,
  not a defect in the test.
- In CI on the PR: every check is green (`test (3.12, shard 1/3..3/3)`, `actionlint`, `guard`,
  `coverage ratchet (gating)`, ...), so the behavioural tests do pass on ubuntu-latest.

## Residual risk (why this is mitigation, not a fix)

- The duplicate restore that causes the 10-minute setup remains: `setup-python` with `cache: 'pip'`
  restores `~/.cache/pip`, then the explicit `actions/cache@v6` step restores the **same directory**
  again, and its `restore-keys` (`pip-${runner.os}-`) still match foreign caches. Nothing in this PR
  changes either line.
- The 124 branch continues to the commit step. That is safe here: both data files are written
  atomically (`_save_json`: tmp + `replace`), so a killed scan cannot commit half-written JSON;
  worst case is a stale/absent picks file and an empty commit.

## Not done

No merge, no branch push, no workflow change from this seat. The pip-cache de-duplication remains
open with its owner.

## Update 2026-12-28 19:12 EST - the residual risk above is superseded

PR #2872 (commit `58b53bc41`, merged 2026-12-28 17:49:55 EST / 22:49:55Z) removed the duplicate
`cache: 'pip'` from `setup-python` in this workflow (+5 -3, one file). It landed 12 minutes BEFORE
this review was pushed, so the "duplicate restore ... remains" bullet above was stale when written.
Measured from `/actions/runs/{id}/jobs`, same method as the table above:

| run | started EST | job | Set up Python | Cache pip wheels | scan |
|---|---|---|---|---|---|
| `52376728339` | 15:14:14 | 723 s cancelled | 644 s | 61 s cancelled | skipped |
| `52397007402` | 17:14:53 | 722 s cancelled | 619 s | 39 s | 16 s |
| `52401769373` | 17:44:43 | 137 s success | 53 s | 2 s | 11 s |
| `52406477450` | 18:15:11 | 109 s success | **0 s** | 40 s | 20 s |
| `52410858440` | 18:44:42 | 103 s success | **0 s** | 42 s | 16 s |

The last two are the first runs after `58b53bc41`: setup-python 0 s, whole job ~105 s. The
silent-cancel mode is no longer reproducible from the cache restore.

Verdict unchanged (APPROVE as a mitigation; not merged by this seat), with two caveats:

1. The premise "setup-python alone took 10m19s" is now historical, not current.
2. 15 (setup) + 8 (scan) = 23 min of step caps inside a 25 min job cap leaves ~2 min for
   install + commit + push retries - if both steps hit their caps the job is still cancelled.

Recorded on the PR as `#issuecomment-8168789725`.
