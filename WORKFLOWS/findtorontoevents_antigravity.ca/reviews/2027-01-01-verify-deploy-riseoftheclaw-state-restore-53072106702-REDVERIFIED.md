# Verify Deploy Rise of the Claw Dashboard - 2027-01-01 (state-restore red)

- Run: 53072106702 (schedule, main, failure, created 2027-01-01T01:53:48Z, head f225f93d2ff6609aeeffadba3666218d08b67e2d), workflow 281978514 (.github/workflows/deploy-riseoftheclaw.yml), run number 8677, attempt 1
- Verdict: **RED_VERIFIED** - real red, root cause is a transient TLS reset on the origin fetch, not a workflow logic defect. No fix applied.
- Evidence class: log-verified (quoted lines asserted as exact substrings of this run's log)

The failing step is `Restore portfolio state for the quality gate` (job 164341762391, steps 1-7 succeeded, 9-23 skipped). This id was resolved from this workflow's own runs endpoint (`actions/workflows/281978514/runs`), not reused from another workflow.

## Verbatim runtime log

```log
2027-01-01T01:56:51.4124304Z curl: (56) OpenSSL SSL_read: OpenSSL/3.5.5: error:0A000126:SSL routines::unexpected eof while reading, errno 0
2027-01-01T01:56:51.4160735Z ##[warning]attempt 1: state fetch failed
2027-01-01T01:57:54.6214298Z curl: (56) OpenSSL SSL_read: OpenSSL/3.5.5: error:0A000126:SSL routines::unexpected eof while reading, errno 0
2027-01-01T01:57:54.6238129Z ##[warning]attempt 2: state fetch failed
2027-01-01T02:00:17.6698323Z curl: (56) Recv failure: Connection reset by peer
2027-01-01T02:00:17.6721514Z ##[warning]attempt 3: state fetch failed
2027-01-01T02:00:17.6723834Z restored portfolio state: 0B
2027-01-01T02:00:17.6728290Z ##[error]portfolio state unavailable after 3 attempts from https://findtorontoevents.ca/audit/data/claudes_test_state.json — quality gate cannot run; failing here so the red names the fetch, not analyze_quality.py
```

## Mechanism

The step curls `https://findtorontoevents.ca/audit/data/claudes_test_state.json` (50webs origin) with a 10 KB size guard and 3 bounded attempts. All three attempts failed at the transport layer: two truncated TLS reads (`unexpected eof`) and one connection reset. No attempt returned a body, so the size guard never fired - `sz` stayed 0 and the step failed by design with the URL in the message. That design is deliberate (bounded retry + attributable failure, added 2026-12-27 after 13 of 60 schedule runs went red at `Run Health Checks` with the same fetch chain). The red is therefore correctly attributed and is not a silent failure.

## Measurements (this tick, 2027-01-01 ~17:30 EST)

- Origin from this host: 3 of 3 requests returned HTTP 200, 3,076,561 bytes, sha256 prefix `8f6de0f4cc8f105d`, 0.2 s each. The origin is healthy now; the 10 KB guard threshold is far below the real payload.
- Frequency: 287 runs of this workflow since 2026-12-26T22:53:46Z, 285 success, 2 failure (this one and 52021040222 at the cutoff itself), 0 cancelled. Pre-fix the same step was red in 13 of 60 runs.
- Fallback mirror: `https://eltonaguiar.github.io/findtorontoevents_antigravity.ca/audit/data/claudes_test_state.json` returns 404 (checked 3 times), so a Pages-host fallback for this URL does not exist today.

## Disposition

The failure is transient network flake against a single origin with no mirror. If the owner wants it hardened, the cheap options are `curl --retry 3 --retry-all-errors` (curl retries 56-class errors itself) or more attempts; neither was applied this tick because the workflow is at 2/287 red and any change to the shared deploy path needs owner review. The later steps were skipped, so this run published nothing.

## Not done

- No fix PR opened; no other workflow reviewed; the ~140 badge-only backlog rows were not worked.
