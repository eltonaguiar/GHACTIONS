# PR #1998: LuxAlgo push retries

- Reviewed 2026-12-10 11:47 UTC: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1998
- Head reviewed: `35dfa11f30d347680ead8bede3753e276d79a98a`.
- Verdict: **CONDITIONAL / NEEDS_ACTION**. The change correctly exits nonzero if all five calls return failure, but does not guarantee that the loop reaches its new error message within the job timeout.

## Finding

`.github/workflows/luxalgo-signals.yml` sets a 15-minute timeout for the entire job. Its push loop can call `safe_push.sh` five times; each invocation starts a fresh default 270-second push budget. The loop also performs a bounded pull and backoff per iteration. Consequently, prolonged failures can consume the job's remaining time before all five calls return, and GitHub can terminate the job without the new `push failed after 5 attempts` annotation. This is a risk from source analysis, not a claim that a particular run experienced it. Use one shared end-to-end deadline or a smaller, coordinated retry budget and leave time for the rest of the job.

## Evidence and limits

- Workflow: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/35dfa11f30d347680ead8bede3753e276d79a98a/.github/workflows/luxalgo-signals.yml#L15-L18 and #L79-L94.
- Helper: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/35dfa11f30d347680ead8bede3753e276d79a98a/.github/scripts/safe_push.sh#L32-L40 and #L225-L230.
- At inspection, GitHub showed nine successful checks, three in progress, and one skipped; this is a point-in-time observation, not final CI status. No push-failure integration test or live workflow run was performed.
