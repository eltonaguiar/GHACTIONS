# PR-2534 — fix(ci): run the hosted DB probe on setup-python so pymysql imports

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- State: **MERGED** to `main` (state re-read 2026-12-22T01:12Z)
- Branch: `fix/hosted-db-probe-setup-python` @ `3c5d3beba3`
- Change: 1 file, +6 / -1 — `.github/workflows/ops-db-egress-probe-hosted.yml`
- PR: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2534

## Defect

`DB Connectivity Probe (GitHub-hosted runner)` never reached a login. It exited 2 at the driver install on every run.

Log lines from run `50915591833` on `main` (2026-12-21T22:33:44Z, workflow_dispatch):

```
  pip: Successfully installed pymysql-1.2.4
INSTALL: FAIL No module named 'pymysql'
```

The same two lines appear in runs `50890773606` (20:22Z), `50887964344` (20:07Z) and `50884710749` (19:49Z). PR #2524 merged at 20:21Z and did not fix it.

The workflow has no schedule. It only runs on `workflow_dispatch`.

## Fix

- Add an `actions/setup-python@v7` step with `python-version: '3.11'` before the login step.
- Remove `--break-system-packages` from the pip call.

Basis: `db-credentials-test.yml`, which the probe's own comment cites, uses `setup-python` with Python 3.11 and a plain `pip install pymysql`, and passes. The exact reason the system-interpreter install was not importable was not established.

## Verification

Run `50915813405` on the fix branch (2026-12-21T22:34:54Z, workflow_dispatch), job `probe`, conclusion `success`:

```
INSTALL: OK pymysql 2.2.8
LOGIN: OK
  SELECT 1       = 1
```

- One minute earlier, `50915591833` on `main` failed in the same way as every earlier run.
- This is the first run of this probe to get past the install and complete a login. It shows `mysql.50webs.com` accepts a login from a GitHub-hosted runner.
- The probe is read-only: `SELECT USER()`, `SELECT CURRENT_USER()`, `SELECT 1`. `permissions: contents: read`.

## State on `main` after the merge

Read from the workflow file on `main` at 2026-12-22T01:12Z (raw file read): line 72 `uses: actions/setup-python@v7`, line 74 `python-version: '3.11'`. No `break-system-packages` remains in the file.

## Open

- No run of this probe on `main` has been read since the merge. The fix was shown on the branch. The probe has no schedule, so a run on `main` has to be started by hand.

## Evidence

- Log lines above: read from the run logs of `50915591833` and `50915813405`.
- Merge state: the pull request's head ref (`3c5d3beba3`) and the workflow file on `main`.
