# torontoevent-rapid-validation — FTP upload retry fix, 2026-12-11

**Verdict: GREEN_VERIFIED** (after fix; the previous code was RED on hosted-runner egress)
run `48729268518` success and the new upload path is visible in its log.

## Defect this closes

Issue #2110: three torontoevent.net deploys failed inside 67 min on 2026-12-11. For this workflow the
failure was run `48709985515` (created 04:00:27Z, failed 2m01s):

```
curl: (28) Connection timed out after 30002 milliseconds
::error::FTP upload failed for: db_config.php rapid_signal_engine.php run_validation.php
```

The deploy step had one `--connect-timeout 30` per file and **no** retry, so a single dropped TLS
connect failed three files and exited 1. Control runs 22 min apart (`48709148002` success 4m04s at
03:57:33Z; `48702498174` success 45s at 03:00:18Z) show script and credentials were fine.

## Change (PR #2112, merged 3bc1cbae at 06:33:32Z)

`ftp_put()` helper: `curl --retry 2 --retry-delay 5 --retry-connrefused --retry-all-errors` inside a
3-attempt shell loop, `--connect-timeout 20 --max-time 120`; prints `uploaded <path> (attempt n/3)` on
success and `::warning` per failed attempt; the PHP loop stops after two consecutive files exhaust all
attempts (host unreachable) instead of retrying the rest. One file changed, +46/−6.

## Run under review

- run id: `48729268518`  workflow_dispatch  conclusion: `success`  head: `3bc1cbae`  duration: `1m20s`
- job `rapid-validation`: success; deploy step 06:34:06 → 06:34:12 (6s)

## Log evidence (verbatim, timestamped)

```
2026-12-11T06:34:07.6859236Z  uploaded rapid_validation/api/db_config.php (attempt 1/3)
2026-12-11T06:34:09.3422280Z  uploaded rapid_validation/api/rapid_signal_engine.php (attempt 1/3)
2026-12-11T06:34:10.9393152Z  uploaded rapid_validation/api/run_validation.php (attempt 1/3)
2026-12-11T06:34:10.9393735Z Files deployed to torontoevent.net
2026-12-11T06:34:12.0547595Z run_validation.php returned HTTP 200, 282 bytes
2026-12-11T06:34:12.0692029Z Status: SUCCESS
2026-12-11T06:34:12.0692664Z Promoted: 13
2026-12-11T06:34:12.7342669Z Initialized: True
2026-12-11T06:34:12.7342977Z Last updated: 2026-12-11 06:34:11
```

The `(attempt n/3)` strings only exist after this merge, so the log proves the new path executed —
not merely that the badge is green.

## Pre-merge verification

Stubbed `curl` under `bash -eo pipefail` (GitHub's default shell flags): fail/fail/success → rc=0 at
attempt 3; all-fail → rc=1 after 3 calls; first-call-success → rc=0, no warnings; 3-file loop breaks
after 2 exhausted files (`UPLOAD_FAILED=" f1.php f2.php"`); clean 2-file loop uploads both,
`UPLOAD_FAILED` empty. `bash -n` clean; YAML parses; actionlint + lint-masking green.

CI Tests `48727394047` on the PR head: 10913 passed, 477 skipped, 87 deselected, 2 xfailed,
1 xpassed in 620.87s.

## Not fixed here

`torontoevent-deploy-riseoftheclaw.yml` already retries 4×45s with per-attempt logging
(`attempt 1..4/4 failed after 45.0s`); its 7.5-min red is the retry budget being consumed by the
egress outage, not a missing retry. Left open in #2110 for an owner decision.
