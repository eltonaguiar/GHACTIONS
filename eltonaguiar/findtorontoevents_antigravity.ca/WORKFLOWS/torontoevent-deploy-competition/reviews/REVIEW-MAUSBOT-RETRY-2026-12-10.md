# Competition deploy: retry and output review

Review only; no workflow fix or deployment was made. Reviewed 2026-12-10.

## Verdict: NEEDS ACTION

The latest run is green after a failed first attempt, but success does not
prove that every intended file reached the site. Missing FTP host or username
also deliberately exits successfully without deploying. A previous review
already identified the per-command lftp failure and timeout risks; this review
adds the latest attempt-specific evidence and corrects its shell-exit analysis.

## Run metadata

- Workflow: `.github/workflows/torontoevent-deploy-competition.yml`
- [Run 48472705702](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48472705702),
  `workflow_run`, main, created 2026-12-10 04:32:21 UTC, head
  `4474f15200a8a47f90399fe0e5427996ff6817c0`.
- Attempt 1: failure, job `148900624032`; attempt 2: success, job
  `148909851493`, updated 04:55:27 UTC. This was the latest run when checked.
- No dependency cache is configured in the workflow; package installation
  runs on each deployment.

## Redacted log excerpts

Line numbers are from `gh run view 48472705702 --attempt N --log`, with
all jobs concatenated, numbered starting at 1. Only non-secret excerpts follow.

```
Attempt 1, line 303: === Deploying Algorithm Competition Arena to torontoevent.net ===
Attempt 1, line 306: ##[error]Process completed with exit code 100.
Attempt 2, lines 314-319: six mkdir errors, 550 Can't create directory: File exists
Attempt 2, line 320: Upload complete
Attempt 2, line 321: === Deployed successfully to torontoevent.net ===
```

Attempt 1 failed after the host guards and before any lftp output. The next
command is apt-get setup; the exact package-manager error is not shown because
the install command redirects its output. Do not claim a specific apt cause.
Attempt 2 logged existing-directory errors, which are not by themselves proof
that a transfer failed. It printed completion but did not verify remote contents.

## Source evidence and fixes

At the run's [exact revision](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/4474f15200a8a47f90399fe0e5427996ff6817c0/.github/workflows/torontoevent-deploy-competition.yml#L33-L133):

- Lines 41-43 return success when FTP host or username is missing; the password
  is not checked. Fail the required deployment explicitly when any credential
  is missing instead of marking it successful.
- Lines 55-124 issue many lftp operations without `cmd:fail-exit`; lines
  122-123 print completion and exit the session regardless of intermediate
  failures. Make required transfers fail fast and verify expected outputs, while
  handling already-existing directories idempotently before enabling fail-exit.
- Lines 50 and 55-58 install lftp on each run and permit per-operation retries
  under the 30-minute job timeout (line 27). Surface setup diagnostics safely,
  use bounded retries or a session timeout, and consider a maintained runner
  image if repeated install cost matters.
- Correction to the older CONDITION review: the runner log shows
  `/usr/bin/bash -e` (attempt 1, line 297). A non-zero standalone lftp command
  normally terminates this step before the subsequent warning-only `else`;
  the independently supported false-green risks are missing credentials and
  intermediate failures not reflected in lftp's final status.

The failure digest issue recorded attempt 1 before the retry; its failure
entry is therefore stale as to the run's current conclusion, not proof the
retry verified the deployed files.
