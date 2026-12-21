# PR-2534 — fix(ci): run the hosted DB probe on setup-python so pymysql imports

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- State: OPEN, not merged (2026-12-21T22:55Z)
- Branch: `fix/hosted-db-probe-setup-python` @ `3c5d3beba3`, from `main`
- Change: 1 file, +6 / -1 — `.github/workflows/ops-db-egress-probe-hosted.yml`
- Checks: 14 passed, 1 skipped (`Gitleaks tree + recent commits scan`), none failed
- PR: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2534

## Defect

`DB Connectivity Probe (GitHub-hosted runner)` never reached a login. It exited 2 at the driver install on every run.

Log lines from run `50915591833` on `main` (2026-12-21T22:33:44Z, workflow_dispatch):

```
  pip: Successfully installed pymysql-1.2.4
INSTALL: FAIL No module named 'pymysql'
```

The same two lines appear in runs `50890773606` (20:22Z), `50887964344` (20:07Z) and `50884710749` (19:49Z). PR #2524 merged at 20:21Z and did not fix it.

The workflow has no schedule. It only runs on `workflow_dispatch`, so it would not run again by itself and would not appear in a failure digest.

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

## Open

- Not merged. Until it merges, the probe on `main` still fails at the install.
- The probe still has no schedule, so after this merges it will only run when started by hand.

## Evidence

- PR checks and diff: read from the GitHub API on 2026-12-21T22:55Z.
- Log lines above: read from the run logs of `50915591833` and `50915813405`.
