# PR #2899 review - fix(fred): raise the commit/push budget so the hourly refresh can land

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Author: eltonaguiar (owner seat) - reviewed, NOT merged (rule: do not merge other seats' PRs)
- Head: fix/fred-push-budget -> main, MERGEABLE
- Changed: 1 file, +7/-1, `.github/workflows/fred-macro-refresh.yml` only
- Reviewed: 2026-12-29 04:15:00 EST

## Verdict: APPROVE (change is correct and evidence-backed)

The diff raises `MAX_TOTAL_SECONDS` to 900 for the "Commit if changed" step only and
`timeout-minutes` 25 -> 35 for the job. No script logic change. The knob is the one the
shared script documents, and the default it overrides is 360s.

## Evidence (runtime log lines, not badges)

- Run 52469362883 (FRED Macro Refresh, schedule, head 672e86d577) - conclusion `failure`.
  Verbatim lines from its log (`gh run view 52469362883 --log-failed`):
  - `refresh  Commit if changed  2026-12-29T07:54:08.2156097Z === Push attempt 1/8 (budget 360s) ===`
  - `refresh  Commit if changed  2026-12-29T07:59:57.9385577Z ##[warning]commit/push budget 360s is spent - not starting 'git'`
- So the failure mode the PR body describes is real: the 360s push budget was spent while
  the remote was busy; two attempts consumed it.

## PR checks

- test (3.12, shards 1/3, 2/3, 3/3), actionlint (x2), conflict-marker-scan (x2),
  scan-new-additions, schedule-guards, lint-masking, Gitleaks PR diff scan,
  interpreter sentinel (3.11), coverage ratchet (gating): SUCCESS.
- `guard` (push-failure-masking-guard, run 52485431605): CANCELLED - see below. Non-gating:
  branch protection is disabled on this repo (`gh api repos/.../branches/main/protection`
  -> HTTP 404 "Branch protection has been disabled").

## Side finding: guard job times out, not a failure of this PR

- Run 52485431605, job 162370103192: started 2026-12-29T08:51:55Z, concluded `cancelled`
  at 2026-12-29T08:56:57Z = 5 minutes. `.github/workflows/push-failure-masking-guard.yml`
  sets `timeout-minutes: 5` (job), `concurrency: cancel-in-progress: false`.
- The log tail at cancellation is ordinary checkout credential cleanup ("Removing
  credentials config", "Terminate orphan process ... git-remote-https"), i.e. the job was
  killed by its own 5-minute timeout during slow checkout, not by a masking finding.
- Unrelated to PR #2899 (different workflow, different file). Worth a separate issue:
  the guard workflow's 5-minute timeout is too tight for a slow runner checkout.

## Not done

- No merge, no changes to the PR, no issue filed for the guard timeout.
