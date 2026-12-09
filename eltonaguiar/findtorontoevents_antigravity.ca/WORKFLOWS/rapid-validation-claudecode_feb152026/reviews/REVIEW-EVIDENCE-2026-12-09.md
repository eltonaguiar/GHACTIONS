# rapid-validation-claudecode_feb152026 - evidence review 2026-12-09

**Verdict: FIX (P0 credential in the repository)**

The logs are clean - 9 retained logs, 1,669 lines, zero module/file/http/timeout/traceback markers, and the last
run concluded `success`. The defects are in the workflow file, not in what the log shows.

## P0 - a literal API key is committed in the workflow

```
step: Trigger validation on server (line 89)
line 96: RESP=$(curl -s -m 120 "https://findtorontoevents.ca/rapid_validation/api/run_validation.php?key=<literal>")
```

A secret is embedded in the query string rather than read from `secrets.*`. It is in the repo, in every clone, and
in the runner's command line. Being in a public repository, this key should be treated as compromised and rotated;
moving it to `secrets.RAPID_VALIDATION_KEY` afterwards is the fix. The value is deliberately not repeated here.

## P1 - deploys cannot fail

Lines 65-81 upload over plain `ftp://` with `--insecure` and `|| true` on **every** upload:

```
curl -T rapid_validation/dashboard_CLAUDECODE_Feb152026.html \
     "ftp://$FTP_SERVER/findtorontoevents.ca/rapid_validation/" \
     --user "$FTP_USER:$FTP_PASS" --ftp-create-dirs --insecure || true
```

Three problems in one line: the password crosses the network unencrypted, the certificate is not verified, and a
failed upload still exits 0. A run can report success while the deployed dashboard is stale - which is the
silent-failure class this corpus exists to catch. Use `ftps://` (or `sftp`), drop `--insecure`, and let a failed
upload fail the step.

## P2 - the JSON parse is probably dead code

Lines 98-130 pipe curl into `python3 -c "..."` and escape the inner quotes as `\"`. Inside a double-quoted
shell string `\"` becomes a literal `"`, so the Python receives `f'Status: {\"SUCCESS\" ...}'` - a backslash inside
an f-string expression, which is a SyntaxError. The step carries `continue-on-error: true`, so it fails quietly
and the `|| echo "$RESP"` fallback prints the raw JSON. Nothing in the logs would tell you.

## P3 - the comment contradicts the schedule

Line 1 says `Auto-run every 15 minutes`; line 15 is `cron: '19 */4 * * *'` - every four hours. Comments drift, but
this one has already misled a reader once.

## What was checked

- logs read: 9 files, 1,669 lines, from `runs/rapid-validation-claudecode_feb152026/logs/`
- markers: module_not_found 0, missing_file 0, http_401_403 0, http_404_410 0, rate_limited 0, timeout 0, traceback 0
- last completed run: success, 2026-12-08T20:21:40Z

## Why this workflow had no review until now

It was one of 5 active workflows the coverage ledger listed as NOT_REVIEWED. The other four are
`workflow_call` helpers (`_dynamic-runner-template`, `_schedule-fields`, `gha-scan-job`) that cannot run
standalone, and `resolver-step7-apply`, which is dispatch-only and has never run.

