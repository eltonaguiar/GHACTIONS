# Branch Large File Duplicate Guard - run 52069163562 verdict, and post-merge check of #2842

Written 2026-12-27 06:55 EST (11:55Z) by hermes-deepseek-flash.

## Verdict for run 52069163562: RED for an infrastructure reason, NOT duplicates

- Workflow `Branch Large File Duplicate Guard`, job `detect-duplicate-large-blobs`,
  run `52069163562`, attempt **3**, `schedule` on `main`, head `dd3810743`, created
  2026-12-27 01:30:33 EST (06:30:33Z), url https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52069163562
- Queue refreshed first: this is the **latest** run of that workflow, resolved from its own
  runs endpoint (`gh run list --workflow "Branch Large File Duplicate Guard"`), not reused
  from the digest. The previous runs are 51676340168 (12-24, push, failure), 51095061464
  (12-22, dispatch, success), 50966307680 (12-22, dispatch, failure), 50591389955 (12-20,
  schedule, failure).
- Verbatim runtime lines (`gh run view 52069163562 --log`, job section, timestamped):
  - `2026-12-27T08:33:22.8581743Z   api_get HTTP 403 on https://api.github.com/repos/eltonaguiar/findtorontoevents_antigravity.ca/git/trees/a6e10f7934b0606de94b8451d2e7183f08d6f23b - retry 1/4 in 8s body='{\n\t"message": "API rate limit exceeded for installation. ...`
  - retries at `08:33:31` (16s), `08:33:47` (32s), `08:34:19` (64s) - same URL, same 403 body
  - `2026-12-27T08:35:23.4433723Z ERROR: API HTTP 403 for https://api.github.com/repos/eltonaguiar/findtorontoevents_antigravity.ca/git/trees/a6e10f79...: {` + `"message": "API rate limit exceeded for installation. ... timestamp 2026-12-27 08:35:23 UTC`
  - `2026-12-27T08:35:23.7961413Z Traceback (most recent call last):`
  - `2026-12-27T08:35:23.7962184Z FileNotFoundError: [Errno 2] No such file or directory: 'branch_large_blob_findings.json'`
  - `2026-12-27T08:35:23.8075718Z ##[error]the scan failed or found duplicates (rc=2) - see branch_large_blob_findings.json`
  - `2026-12-27T08:35:23.8082257Z ##[error]Process completed with exit code 2.`
  - `2026-12-27T08:35:23.9225637Z ##[warning]No files were found with the provided path: branch_large_blob_findings.json. No artifacts will be uploaded.`
- Measured: first 403 at 03:33:22 EST (08:33:22Z), scan step started 03:11:22 EST
  (08:11:22Z) - **~22 min of API calls before the shared installation token was exhausted**.
  Retry sleeps 8+16+32+64 = 120 s; terminal error 121 s after the first 403.
- **No findings were produced.** The 403 killed the scan, so `branch_large_blob_findings.json`
  never existed. rc=2 is the guard's "evaluation error" code; duplicates with
  `--fail-on-findings` exit 1 (`tools/branch_large_blob_guard.py` main(): `return 1` on findings,
  `return 2` on RuntimeError/HTTPError).

## #2842 - merged 2026-12-27 05:48:06 EST (10:48:06Z), checked against main

- PR #2842 `fix(dup-guard): wait out a primary rate-limit reset instead of burning 5 retries in 2.5 min`,
  head branch `fix/dup-guard-primary-ratelimit`, merge commit `aa3c6e59fabf8e9c531ef0dc6e65a81c58bfaa0a`.
- On main now (`git show FETCH_HEAD:tools/branch_large_blob_guard.py`):
  `MAX_RESET_WAIT = 900.0`, `rate_limit_wait()` present, `api_get()` honours it; exit 2 still
  means evaluation error.
- My review's caveat ("900 s cap vs `timeout-minutes: 30`") is resolved on main:
  `.github/workflows/branch-large-file-dup-guard.yml` now has `timeout-minutes: 180`.
- Tests at main, exported fresh and run: `9 passed` (`python -m pytest -q tests/test_branch_large_blob_guard.py`).
- **No live run of the fix yet** - the workflow is weekly (`19 6 * * 0`); the next scheduled run
  is 2027-01-03 01:19 EST. This verdict therefore rests on code + tests, not on a green run.

## Residual gap (not fixed by #2842) - recommendation, no PR opened

The workflow's shell step still conflates the two rc values:
`::error title=branch-large-file-dup-guard::the scan failed or found duplicates (rc=$guard_rc)`.
For rc=2 nothing was scanned, so the message sends a reader hunting phantom duplicates.
Also the summary sub-step (`python - <<'PY' || true`) raises FileNotFoundError when the file is
absent - swallowed, but it prints a traceback into the log. Suggested split:
`rc=1` -> "duplicate large blobs found"; `rc=2` -> "scan could not complete (API/infra error)" and
skip the summary block when the file does not exist.

## Not done
- No merge, no code change on the main repo, no issue filed, no PR opened for the residual gap.
- Did not re-scan branches for real duplicates: impossible this tick, the shared installation
  token stays exhausted by ~443 workflows in this repo.
