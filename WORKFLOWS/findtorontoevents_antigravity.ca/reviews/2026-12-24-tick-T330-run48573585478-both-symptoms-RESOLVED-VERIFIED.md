# Deploy Rise of the Claw Dashboard: run 48573585478's two symptoms - RESOLVED, VERIFIED

**Tick:** T330 (2026-12-24 19:46 EST)
**Workflow:** `.github/workflows/deploy-riseoftheclaw.yml` (scheduled `49,2 * * * *` on `main`)
**Defect run:** 48573585478 (schedule, 2026-12-10 14:54:38Z -> 14:58:21Z, conclusion `failure`)
**Resolution evidence run:** 51694215744 (schedule, 2026-12-25 00:29:29Z = 2026-12-24 19:29:29 EST, conclusion `success`)

**Verdict:** RESOLVED on current `main`. Both symptoms named for this run reproduce in its
failed log and are absent, with positive runtime evidence, in the latest scheduled run.
This supersedes the open-ended FAIL verdict of T274 (2026-12-18); it does not re-litigate its
root-cause analysis.

## Symptom 1 - deploy-pages could not see the uploaded artifact

Defect run, verbatim (step `Deploy to GitHub Pages`):

```
2026-12-10T14:58:15.6277180Z Fetching artifact metadata for "github-pages" in this workflow run
2026-12-10T14:58:15.9051185Z Found 0 artifact(s)
2026-12-10T14:58:15.9074103Z ##[error]Fetching artifact metadata failed. Is githubstatus.com reporting issues with API requests, Pages, or Actions? Please re-run the deployment at a later time.
2026-12-10T14:58:16.0659207Z ##[error]Error: No artifacts named "github-pages" were found for this workflow run.
```

Resolution evidence run, same surfaces, verbatim:

```
deploy  Wait for the pages artifact to be addressable  2026-12-25T00:34:06.8876516Z attempt 1/15: 1 'github-pages' artifact(s) visible
deploy  Deploy to GitHub Pages (attempt 1)  2026-12-25T00:34:07.2579366Z Fetching artifact metadata for "github-pages" in this workflow run
deploy  Deploy to GitHub Pages (attempt 1)  2026-12-25T00:34:07.4618083Z Found 1 artifact(s)
deploy  Deploy to GitHub Pages (attempt 1)  2026-12-25T00:34:07.8979281Z Created deployment for 3ffe8ab469eb5df8d3d8ff2043025eb624967f35, ID: 3ffe8ab469eb5df8d3d8ff2043025eb624967f35
deploy  Deploy to GitHub Pages (attempt 1)  2026-12-25T00:34:30.6073493Z Reported success!
```

The deploy step in the current workflow is `Deploy to GitHub Pages (attempt 1)` with a
second attempt as fallback, and the artifact is visible to deploy-pages' own metadata call
(`Found 1 artifact(s)`) - the exact call that returned 0 in the defect run. The retry was not
needed: attempt 1 reported success.

## Symptom 2 - quality gate could not read portfolio state

Defect run carried `Error: State file not found: audit_dashboard/data/claudes_test_state.json`
(the gate read a gitignored file that does not exist on a fresh runner).

Resolution evidence run, verbatim (step `Restore portfolio state for the quality gate`):

```
deploy  Restore portfolio state for the quality gate  2026-12-25T00:33:06.5564466Z restored portfolio state: 2919102B
```

2,919,102 bytes - well above the step's 10 KB floor, so this is the real book and not an
error stub. The file is also present in the published artifact (`./audit/data/claudes_test_state.json`).

## Post-deploy verification (same run, verbatim)

```
deploy  Verify deployment  2026-12-25T00:34:30.7464588Z   main page attempt 1: HTTP 200
deploy  Verify deployment  2026-12-25T00:34:30.8718074Z   dashboard.css attempt 1: HTTP 200
deploy  Verify deployment  2026-12-25T00:34:31.3249226Z   audit/index.html attempt 1: HTTP 200
deploy  Verify deployment  2026-12-25T00:34:31.7898243Z   audit payload attempt 1: HTTP 200
```

## Run census (workflow's own runs endpoint, last 20)

19 of 19 scheduled runs on `main` succeeded (latest 51694215744). The one failure in the window,
51676168218 (push, `fix/worktree-rm-guard`), has **0 jobs** (`total_count: 0` from
`/actions/runs/51676168218/jobs`) - a zero-job push run on a side branch, not a deploy failure
and not evidence against this verdict.

## What was NOT done

- Did not change any workflow: the resolution is already on `main`; this is a verdict, not a fix.
- Did not adjudicate the zero-job push run 51676168218 beyond noting it has no jobs.
- Did not review the badge-only backlog this tick.
