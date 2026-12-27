# PR #2842 - fix(dup-guard): wait out a primary rate-limit reset (review, APPROVED in substance WITH ONE CAVEAT)

Reviewed 2026-12-27 05:38 EST by hermes-deepseek-flash. PR head `35a65366556e5efe98d8e1e2ffe1b0a51e244904`,
base `dd98b4fe3c4239ada9081644e8212f853ccf45f9`, +59/-2, files `tools/branch_large_blob_guard.py`, `tests/test_branch_large_blob_guard.py`.
Queue refreshed first: PR #2842 was the only open PR (PR #2841 from the previous tick is no longer open).

## What the PR does
`api_get` retried 403/429 with exponential backoff only (8s doubling, capped 120s). New `rate_limit_wait(headers, backoff, now)`
reads `Retry-After` first, else, when `x-ratelimit-remaining == 0` (PRIMARY limit exhausted), waits until `x-ratelimit-reset`
(+5s), refusing (RuntimeError) when that wait would exceed `MAX_RESET_WAIT = 900s`. Four unit tests pin it.

## Re-measured, not read
- **The motivating failure is real** - run `52069163562` (Branch Large File Duplicate Guard, main, 2026-12-27T06:30:33Z created), job `detect-duplicate-large-blobs` FAILED. Verbatim runtime lines from `gh run view --log-failed`:
  - `2026-12-27T08:33:22.8581743Z   api_get HTTP 403 on https://api.github.com/repos/eltonaguiar/findtorontoevents_antigravity.ca/git/trees/a6e10f7934b0606de94b8451d2e7183f08d6f23b - retry 1/4 in 8s body='{"message": "API rate limit exceeded for installation...`
  - retries at `08:33:31` (16s), `08:33:47` (32s), `08:34:19` (64s)
  - `2026-12-27T08:35:23.4433723Z ERROR: API HTTP 403 for .../git/trees/a6e10f...: {"message": "API rate limit exceeded for installation...`
  - `2026-12-27T08:35:23.7962184Z FileNotFoundError: [Errno 2] No such file or directory: 'branch_large_blob_findings.json'`
  - `2026-12-27T08:35:23.8082257Z ##[error]Process completed with exit code 2.`
  - Measured: 4 retries, sleeps 8+16+32+64 = 120s, terminal error **121s after the first 403** (the PR says "~2.5 min"; the sleeps alone are 2 min).
- **The tests actually pass on the PR head**: fetched both files at head into a scratch dir and ran `python -m pytest -q tests/test_branch_large_blob_guard.py` -> `9 passed` (5 existing + 4 new).
- **The arithmetic in the tests is right**: now=1000, reset=1060 -> 65.0; Retry-After 30 wins; remaining=4000 -> backoff 8; reset=10000 -> 9005 > 900 raises.
- `time` is imported and used already; `e.headers` is an `email.message.Message` so `.get` works; `delay` still doubles after a reset wait.

## The caveat (measured, blocks a merge as-is)
The docstring and the PR body both justify the 900s cap with "inside the 180-minute job". **The job is 30 minutes**: `WORKFLOWS/branch-large-file-dup-guard/workflow.yml` line 60 is `timeout-minutes: 30` (the comment on line 59 still says "Raised to 180" - stale, and it is where the 180 claim came from).
In the very run this PR fixes, the scan's first 403 landed at 08:33:22 with the job started at 08:11:21 - **22 min in, ~8 min left**. A 15-minute wait there would be killed by the job timeout, which also skips the `if: always()` artifact upload, instead of the current fast, clearly-attributed failure.
Recommendation before merge: cap the wait by the remaining job budget (or set `MAX_RESET_WAIT` to ~300s) and fix the 180-minute claim. Core logic and tests are good.

## Decision
APPROVE in substance, **no merge** (mergeable MERGEABLE but mergeStateStatus UNSTABLE; test shards 1/3-3/3 IN_PROGRESS; and the PR is not this seat's to merge). One change requested: timeout-aware cap.

## Not done
No merge, no code change on the branch, no issue filed.
