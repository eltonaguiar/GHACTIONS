# Deploy-family FTP silent-failure audit — 2026-12-09

Scope: every deploy-family workflow on `eltonaguiar/findtorontoevents_antigravity.ca` at main
HEAD `015f7d4fce2a314094b6da8d6adca9f3e041bef9` (pushed 2026-12-09T12:56:38Z). Repo has 423
workflow files; 23 match the deploy family (`deploy-*.yml`, `torontoevent-deploy-*.yml`,
`backtest-and-deploy.yml`, `torontoevent-backtest-and-deploy.yml`). All 23 YAMLs were pulled
from raw.githubusercontent.com at main and parsed with PyYAML; 25 FTP transport deploy steps
found (excluding install/verify steps).

## 1. Silent-failure vector still open: continue-on-error on FTP deploy steps

| workflow | line | step | retry loop |
|---|---|---|---|
| deploy-alpha-dashboard.yml | 58 | Deploy to findtorontoevents.ca (50webs) via FTP | no |
| deploy-alpha-dashboard.yml | 110 | Deploy to torontoevent.net via FTP | no |
| deploy-competition-to-site.yml | 175 | Mirror to tdotevent.ca via FTP | no |
| torontoevent-deploy-live-monitor.yml | 264 | Deploy live-monitor/api/ to findtorontoevents.ca (50webs) | no |
| torontoevent-deploy-riseoftheclaw.yml | 130 | Deploy to torontoevent.net via FTP | no (only a TLS->plain fallback) |
| torontoevent-deploy-riseoftheclaw.yml | 239 | Deploy to findtorontoevents.ca (50webs) via FTP | no (annotated: 50webs intermittent, torontoevent.net primary) |

6 FTP deploy steps across 4 workflows can fail while the run reports green. None of the six has
a retry loop, so a transient FTP error is both swallowed AND not retried.

Extra swallow in torontoevent-deploy-live-monitor.yml: the upload loop itself discards curl
status (`curl -T ... || echo "  WARNING: failed to upload $filename"`, lines 261/310 area) on top
of `continue-on-error: true` on the step — double suppression.

Non-deploy steps that also carry continue-on-error (intentional, not FTP transport):
deploy-battleground-ftp.yml "Verify URLs", torontoevent-deploy-riseoftheclaw.yml line 340
informational health check.

## 2. Retry hardening: only 2 of 23 workflows

Real retry loops (3 attempts + backoff) exist only in the two workflows fixed on
2026-12-09 (`0a20448cc6c7`):

- deploy-battleground-ftp.yml — 2 steps
- deploy-findcryptopairs-ftp.yml — 2 steps

The other 21 FTP deploy steps have no retry. They fail red (good) or are swallowed by the 6
`continue-on-error` steps above (bad).

## 3. Latest main-branch runs (monitoring)

Snapshot 2026-12-09T13:0xZ, `gh run list --branch=main --limit 1` per workflow:

- 21 of 23 latest completed runs: success
- 2 in_progress at snapshot: deploy-competition-to-site.yml run 48307088085 (12:57:42Z),
  deploy-riseoftheclaw.yml run 48306639056 (12:55:08Z)
- 0 failures on main

Log-level proof the green runs actually deployed (not green-but-empty):

- deploy-alpha-dashboard run 48164839306: " Uploaded index.html (191291 bytes)" on BOTH hosts,
  then " findtorontoevents.ca/alpha/ deployed" / " torontoevent.net/alpha/ deployed".
- torontoevent-deploy-live-monitor run 48195402932: 37 PHP uploads + 5 frontend uploads, zero
  runtime "WARNING: failed to upload" lines, ends "=== 50webs deploy complete ===".
- deploy-competition-to-site run 48304744837: "ftp host source: set; user: set; pass: set" and
  "=== Deployed to findtorontoevents.ca ===".
- deploy-riseoftheclaw run 48303110168: both FTP step logs contain no runtime warning; step 11
  "Verify deployment" success.
- deploy-battleground-ftp run 48299353158 / deploy-findcryptopairs-ftp run 48303335708: retry
  code path compiled, 0 retries consumed.

## 4. Today's only deploy-family reds are branch-only YAML breakage

- deploy-alpha-dashboard run 48284692788 (10:47:09Z, failure)
- torontoevent-deploy-live-monitor run 48284675465 (10:47:03Z, failure)

Both are `push` runs on branch `fix/forward-trackers-20261209` at head_sha
`73ce5df93dc496d6691258f564bfec7488729149`, and both report `total_count: 0` jobs — the workflow
file does not parse. The branch copies contain merge conflict markers: 2 `<<<<<<<` in
deploy-alpha-dashboard.yml and 8 in torontoevent-deploy-live-monitor.yml. Main copies parse
cleanly. These runs therefore do not indicate deploy breakage; they are the stale
conflict-marker branch already tracked by t_7eb1096d, and must not be repaired by editing main.

## 5. Recommended fix (one workflow at a time, no gate relaxation)

For each of the 6 steps: wrap transport in a 3-attempt loop with 10s backoff, `sys.exit(1)` /
`exit 1` on exhaustion, and delete `continue-on-error: true`. Pattern already proven in
deploy-battleground-ftp.yml (MAX_RETRIES=3, sleep 10). Highest value first:

1. torontoevent-deploy-live-monitor.yml (per-file `|| echo` + step-level swallow)
2. deploy-alpha-dashboard.yml (two unretried swallowed hosts)
3. deploy-competition-to-site.yml (mirror host, silently skipped when creds absent)
4. torontoevent-deploy-riseoftheclaw.yml (keep the documented 50webs fallback but fail the step
   when BOTH hosts fail)

## Evidence files

- `C:/Users/zerou/AppData/Local/hermes/cache/scratch/deploy_audit_20261209/` — 23 main YAMLs,
  log_<run>.zip for 6 runs, steps.json, ftp_steps.json, latest_main_runs.json
