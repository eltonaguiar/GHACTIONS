# torontoevent-deploy-live-monitor — GREEN_VERIFIED (was RED)

**Run:** 48317578356 (2026-12-09T13:54Z, `workflow_dispatch` on `main`, conclusion: success)
**Verdict changed:** RED -> GREEN_VERIFIED. The RED label did not survive a re-read of the current run.

## Why RED was wrong

The row was marked RED ("log shows a real failure"). The latest run on `main` is a success, and the
log shows the deploy doing its job with a real, verified side effect:

```
=== Deploying live-monitor/api/ to torontoevent.net ===
Uploading sports_failover_config.php ...
Uploading sports_failover_proxy.php ...
Uploading sports-failover.js ...
=== Deploying to findtorontoevents.ca (50webs) ===
Uploading stub sports_failover_proxy.php
Uploading stub sports_failover_config.php
OK https://torontoevent.net/live-monitor/api/goldmine_maintenance.php?action=status (200)
OK https://torontoevent.net/live-monitor/api/spike_scanner.php?action=status (200)
WARN https://torontoevent.net/live-monitor/api/goldmine_tracker.php?action=alerts (500) - may be slow on first run
```

Uploads happened, two endpoints answered 200, and the FTP target guards fired (`OK(assert_ftp_host):
host '***' satisfies reject='50webs'` / `reject='ejaguiar'`).

## The two caveats, both disclosed rather than masked

1. `WARN ... goldmine_tracker.php?action=alerts (500) - may be slow on first run` — a 500 from an
   endpoint the step itself just pushed. It is labelled WARN and the run stays green. Disclosed, so
   not a masked failure; but it is a live endpoint returning 500 and nothing re-checks it later.
2. `##[warning]secret FREECRYPTO_API_KEY is not set - writing a blank value (the source is disabled,
   no key is embedded)` — a blank credential is written into a generated config. The message says this
   is deliberate; it is the kind of blank-value write that becomes a silent outage if the source is
   ever re-enabled without setting the secret.

## Measuring note

My first pass counted 3 `::error` and 13 `ERROR` lines in this log and nearly called it a masked
failure. All of them were **echoed script text**, not output: `gh run view --log` renders ANSI as the
literal caret sequence `^[[36;1m`, so filtering on a real escape character after stripping escapes
finds nothing. Filter on the literal `^[[` prefix instead. Real annotations in this run: 0.

## What the next run must show

`goldmine_tracker.php?action=alerts` at 200, or the WARN promoted to a failure with the reason. A blank
`FREECRYPTO_API_KEY` should be an explicit skip, not a silently written empty value.
