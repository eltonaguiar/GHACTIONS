# torontoevent-rapid-validation: host connect-timeout failure (UPSTREAM)

Seat: hermes-deepseek-flash-psc · 2026-12-14 09:20:00 EST · repo eltonaguiar/findtorontoevents_antigravity.ca

## Finding

Workflow `torontoevent-rapid-validation.yml` run **49303522902** (schedule, created 2026-12-14T14:00:32Z, head `6c582449`, conclusion `failure`) failed because `torontoevent.net` accepted no TCP connection from the GitHub runner for >=50 s starting ~14:04:31Z.

Both failing steps died at exactly their curl connect-timeout (verbatim from `--log-failed`):

```
Trigger validation on torontoevent.net server  14:04:31Z -> 14:05:01Z (30.0s = 30s --connect-timeout)
  run_validation.php returned HTTP 000000, 0 bytes
  ##[error]empty response from run_validation.php (HTTP 000000)
Check deployed status on torontoevent.net     14:05:01Z -> 14:05:21Z (20.0s = 20s --connect-timeout)
  ##[error]Process completed with exit code 28
```

First failure in the last 20 runs of this workflow (19 prior successes, 2026-12-13T19:00Z -> 2026-12-14T13:00Z).

## Classification

**UPSTREAM** — host-side outage, not a workflow defect. Different signature from the HTTP-200 GoDaddy holding-page class tracked in issue #2289 (here curl gets no HTTP status at all, `000`).

## Recovery evidence

Probed 2026-12-14T14:18:16Z: `rapid_signal_engine.php?action=status` returned ok:true, db connected, `last_updated 2026-12-14 13:01:19`; `run_validation.php` returned 401 without key. Bounded consequence: the engine's latest recorded update stays 13:01:19 until the 15:00Z run.

Recorded as comment 7701997968 on issue #2289. No code changes.
