# torontoevent-deploy-riseoftheclaw - RED (run 53071849945, 2026-12-31 tick)

- **Verdict:** RED (runtime-verified; supersedes the 2026-12-31 GREEN_VERIFIED from run 53020291223)
- run: 53071849945 (schedule, main, failure, created 2027-01-01T01:51:24Z, head 18f731103f00890b8dba4fcffed2dad728edb96c, attempt 1/1)
- workflow: .github/workflows/torontoevent-deploy-riseoftheclaw.yml ("[torontoevent.net] Deploy Rise of the Claw", run 9469)
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines, ANSI-stripped, asserted as exact substrings of this run's log - 8/8 PASS)

```text
2027-01-01T01:57:08.8354972Z ftplib.error_temp: 421 Home directory not available - aborting
2027-01-01T01:57:08.8431487Z ##[error]Process completed with exit code 1.
2027-01-01T01:57:08.8620554Z primary_deployed=failure
2027-01-01T01:57:08.8620963Z mirror_deployed=success
2027-01-01T01:57:19.0374423Z *** main: 200
2027-01-01T01:57:34.0466722Z findtorontoevents.ca main: 000000
2027-01-01T01:57:49.0536507Z curl: (28) Operation timed out after 15001 milliseconds with 0 bytes received
2027-01-01T01:57:49.0802567Z ##[error]deploy_stamp.json run_id='' != GITHUB_RUN_ID='53071849945' (HTTP 200 on previous files is not a deploy)
```

## Mechanism

The 50webs (primary) FTP leg died at TLS login: `ftplib.FTP_TLS(...).login()` raised `error_temp: 421 Home directory not available - aborting`. The mirror host deployed and answered HTTP 200 (`*** main: 200`; the host is a masked secret), but the primary never accepted a file, so `primary_deployed=failure`, the primary site probe returned `000000` (curl timed out), and `deploy_stamp.json` still carried the previous run's id - the verify step correctly failed the run instead of trusting the old HTTP 200 pages.

Code-level observation (from the workflow source on main, not from the log): in the 50webs step the connect/login block sits BEFORE the `for attempt in range(1, MAX_RETRIES + 1)` loop, so a 421 at login is an unhandled traceback - the retry/backoff machinery that exists for uploads never runs for a transient login failure. The mirror step's login is inside its try block. This run is one of the intermittent 421s: the run 28 minutes earlier (53068681742, 01:23Z) succeeded on the same workflow.

## Next run must show

A successful run must print ` Deployed N files to findtorontoevents.ca (50webs)` and `primary_deployed=success`, with `primary_stamp_run_id=<that run id>`. If 421 repeats, the login retry gap above is the thing to fix (move connect/login inside the retry loop or catch `ftplib.error_temp`).

## Not done

No workflow fix and no PR this tick; the verdict records the measured failure. The 421 is server-side/intermittent, so a retry fix would only paper over it, not prove it gone.
