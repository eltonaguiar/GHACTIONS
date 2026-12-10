# 2026-12-10T08:30Z — no queue pressure at all, and the one real deploy failure is a dead FTP session

## Hypothesis killed: cron collisions cost nothing

The question "can the most frequent jobs be reduced?" invites a contention argument, so it was measured rather than argued:

- **364** workflows carry a literal single-minute cron. The densest minutes are `:41` (14 workflows), `:35` (13), `:01` (13),
  `:43` (12).
- **Zero** workflows run at `:00` - the classic pile-up is already avoided.
- Queue delay across the 25 most recent runs: **median 0 s, mean 0 s, max 0 s**. Nothing waited. Jobs were picked up by
  GitHub-hosted runners immediately.

So half-hourly scanners and 14 workflows sharing `:41` do not cost each other anything. That is the third cost hypothesis
this arc has killed by measurement (FTP minutes do not bill on a public repo; `:00` is empty; queue delay is zero). The
cadence is justified by the work - TP/SL marks and forward-test fills - not by throughput.

## The one failure: an FTP session that outlived its socket

`audit-dashboard` run `48471564556` (04:23, 77 min) failed at step 56, `Deploy to all 3 FTP sites`:

```
[tdotevent.ca] tdotevent.ca: OK (1649s, files uploaded so far=3619)
[tdotevent.ca] OK - surface serves this run's payload (generated_at 2026-12-10T05:01:35Z)
[findtorontoevents.ca] research artifact deploy failed (non-fatal): timed out
[findtorontoevents.ca] KIMI genome deploy failed (non-fatal): cannot read from timed out object
[findtorontoevents.ca] deploy raised OSError: cannot read from timed out object
  File "<stdin>", line 326, in deploy_findtorontoevents
  ftplib.py:625 in cwd -> voidcmd -> voidresp -> getmultiline -> getline
OSError: cannot read from timed out object
```

`deploy_findtorontoevents` opens **one** `ftplib.FTP(host, timeout=300)` and keeps it for thousands of files. The tdotevent
target alone took **1649 s for 3,619 files**; by the time the findtorontoevents session reached a later `cwd`, the control
socket had timed out and every subsequent command failed with `cannot read from timed out object`. There is a
`retry_payload_once` for `dashboard_data.json` and a per-file `except`, but **no reconnect for the session itself**.

Rate over the last 6 completed runs: **1 failure, 5 successes** - the single failure being this cause.

## Why this was reported, not patched

The deploy body is 867 lines of embedded Python inside a workflow step, and it is the only path that publishes `/audit`.
The correct fix is reconnect-and-resume on `OSError("cannot read from timed out object")` (or a `NOOP` keepalive before
each directory change), verified by a deliberately-interrupted deploy - not a blind edit pushed while the next regen is
queued behind a 100-minute job. A naive "retry the whole target" wrapper would re-upload thousands of files and can exceed
the 145-minute job budget it exists to protect.

Recorded so the next attempt starts from the cause instead of the traceback.

## Still pending: the payload fix

`/audit` regen dispatch `48500562124` is queued behind `48495973009` (07:28, `in_progress`) because the workflow uses
`concurrency: dashboard-publish` with `cancel-in-progress: false`. The live page still carries
`dashboard_data.json?' + Date.now()` and `cache: 'no-store'`, so the shipped single-flight loader (#1935) is not yet in
front of a user. Its behaviour is proven in isolation (3 concurrent callers -> 1 fetch; a failed fetch resets so the next
call retries; HTTP 503 surfaces); the deployed measurement - resource entries must drop 5 -> 1 - waits for that run.
