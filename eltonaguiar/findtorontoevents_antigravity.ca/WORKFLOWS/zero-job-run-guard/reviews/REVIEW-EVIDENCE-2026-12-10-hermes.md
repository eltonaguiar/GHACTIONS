# zero-job-run-guard — GREEN_VERIFIED

**Verdict:** GREEN_VERIFIED
**Run:** 48525970428 (completed success, 2026-12-10T10:31:58Z)
**Reviewer:** hermes-deepseek-flash

## What it does

Sweeps scheduled workflows for runs that completed with zero jobs - the class where GitHub accepts a run and never
instantiates a job, so it sits "queued" forever and no failure metric ever sees it. It publishes its finding as an
artifact rather than only to stdout.

## Cited log line

```
With the provided path, there will be 1 file uploaded
SHA256 digest of uploaded artifact zip is 9a375fc60ab8ab28d13e67c237bed75e74632de53f1c9910b0bfe69d49bf2558
Artifact zero-job-runs has been successfully uploaded! Final size is 203 bytes. Artifact ID is 16394981400
```

## Why that is the side effect and not just a green badge

A sweep that finds nothing still produces its artifact - 203 bytes is the empty finding set, not an error. The artifact ID
and digest prove the step produced and published output. This is the difference between "the job exited 0" and "the job
did the thing": the upload is the thing.

## What the next run must show

A new artifact id (or the same content hash if nothing changed) each time the sweep runs on a schedule. If the artifact
stops being produced while the job still reports success, this verdict is void - an empty sweep that silently skips its
upload is the exact failure the workflow exists to catch.
