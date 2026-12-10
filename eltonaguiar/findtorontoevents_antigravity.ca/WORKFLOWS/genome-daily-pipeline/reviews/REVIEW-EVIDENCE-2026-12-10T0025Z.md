# genome-daily-pipeline - the 530 is real, intermittent, and now loud

- **workflow:** genome-daily-pipeline
- **category:** scheduled
- **event_type:** schedule
- **schedule:** daily-ish (runs observed 10:53, 12:22, 15:16, 18:17, 21:13, 22:55)
- **status:** active
- **verdict:** RED (was SILENT_FAILURE - the masking is gone)
- **priority_quadrant:** Q2
- **csv metrics:** 25 runs sampled - 5 failure, 15 success, 5 cancelled (20% failure)

## Mechanism

`Deploy to tdotevent.ca` uses `FTP_SERVER/USERNAME/PASSWORD_TDOTEVENT` through `SamKirkland/FTP-Deploy-Action`. The login
is rejected with `530 Login authentication failed` on some runs and accepted on others, and the step's failure now fails
the job.

## Cited evidence

Run `48425268119` (2026-12-09T22:55Z, failure), step `Deploy to tdotevent.ca`:

```
FTPError: 530 Login authentication failed
    at FTPContext._onControlSocketData (.../FTP-Deploy-Action/.../dist/index.js)
  code: 530
##[error]FTPError: 530 Login authentication failed
```

Run `48406731372` (21:13Z, **success**) deployed the same directory to the same host with the same secret.

## Why "bad credentials" is the wrong reading

| check | result |
|---|---|
| this workflow, 21:13Z | success with `FTP_*_TDOTEVENT` |
| `ops-ftp-matrix`, 09:39Z, same `FTP_PASSWORD_TDOTEVENT` | success |
| four other FTP-deploy workflows, 25 runs each | 25/25 success |
| this workflow's 25 runs | 5 failures |

A stale password does not succeed 90 minutes before it fails, and a host-wide block would not leave four other deploy
workflows untouched. The pattern is a **flaky login** - FTPS handshake, a per-account connection cap on the shared host,
or transient throttling when several deploys overlap.

## What changed in the corpus

The earlier verdict was `SILENT_FAILURE` because run `48371911012` (18:17Z) hit this same `530` and **reported green**.
That masking is gone - the 22:55Z run failed - so the honest verdict is `RED`: a real, intermittent deploy failure that
now costs a run instead of hiding.

## Fix

PR **#1856**: first attempt `continue-on-error: true` with an id, and a retry step gated on
`steps.tdot_try1.outcome == 'failure'` that is **not** `continue-on-error`. One flaky login costs a minute; two in a row
still fail the job.

## What the next runs must show

1. A failing attempt followed by a successful retry -> job green, deploy landed.
2. Two consecutive failures -> job red with `::error`.
3. No run where the job is green and the tdotevent deploy did not land.
