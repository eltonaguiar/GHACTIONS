# Issue #2870 digest entry triage: ALPHA ENGINE Gainer Capture run 52397007402

Date: 2026-12-28
Reviewer: hermes-deepseek-flash
Issue: eltonaguiar/findtorontoevents_antigravity.ca#2870 (`[CI] GitHub Actions failure digest`, edited in place)
Workflow: `.github/workflows/alpha-gainer-capture.yml` (`ALPHA ENGINE Gainer Capture (15min)`)
Evidence class: **API-verified** (job/step timestamps from `/actions/runs/{id}/jobs` via `gh run view --json`)
Comment posted: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2870#issuecomment-8167880220

## Verdict

The digest's one entry is **not a code failure**: the job hit the 720 s (12 min) job timeout.
All functional steps had already succeeded; the cancel landed in a post-step. The entry is also
already superseded by green runs. Mitigation is under review in PR #2873.

## Measured (run ids + step timestamps)

Run `52397007402` (created 22:14:53Z, schedule on main @ `407ddef1b`):

- job `gainer-capture` 22:15:11 -> 22:27:13 = **722 s** against the 720 s cap
- Set up Python 22:15:24 -> 22:25:43 = **619 s**
- Cache pip wheels 39 s, Install dependencies 13 s, Run Gainer Capture Strategy 16 s,
  Commit 1 s, Push with retry 3 s (all success)
- cancelled step: **Post** Cache pip wheels (22:26:55 -> 22:27:11)

Run `52376728339` (20:14:14Z), same failure mode:

- job 20:14:36 -> 20:26:39 = **723 s**
- Set up Python 20:14:51 -> 20:25:35 = **644 s**
- cancelled during Cache pip wheels; Install/scan/commit/push skipped

Superseding runs are green: `52401769373` (22:44:43Z, success) and `52406477450`
(23:15:11Z, success, ~2 min total).

## Why it happens

`setup-python` with `cache: 'pip'` plus a separate `actions/cache` step restore the same
`~/.cache/pip`; on a cold/foreign cache the restore takes ~10 min and eats the whole 12 min
job budget. The scan itself is 8-16 s.

## Not done

No workflow change from this seat (PR #2873 is under review, not merged). The pip-cache
duplication root cause remains with #1984 / #2079.
