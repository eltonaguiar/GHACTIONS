# badge-only T197 - `dispatch-registry-changed`

- run: [48157061140](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48157061140)
- event: push created `2026-12-08T20:43:43Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-12-08T20:43:47.8610181Z dispatch accepted by eltonaguiar/antigravity_review_Nov192026: HTTP 204 on attempt 1`
- supporting: `2026-12-08T20:43:47.6179752Z dispatching fte-registry-changed for source_commit=209f4a774a4f43379221d879bebbc088eeeaa42a (eltonaguiar/findtorontoevents_antigravity.ca)`
- supporting: `2026-12-08T20:43:47.5452675Z payload=$(printf '{"event_type":"fte-registry-changed","client_payload":{"source_commit":"%s","source_repo":"%s"}}' \`
- note: GREEN_VERIFIED — push-triggered dispatcher (3 runs, all 2026-12-08). Run 48157061140: POSTs repository_dispatch event fte-registry-changed to eltonaguiar/antigravity_review_Nov192026 with source_commit/source_repo payload; runtime line confirms HTTP 204 on attempt 1 (204 is the only accepted code; 5xx/429/000 retried with backoff, other 4xx fails fast). Follow-up step closes any open [fast-path] issue on acceptance. Reviewer token is masked (REVIEW_DISPATCH_TOKEN: ***). Dispatch-only: no repo writes, last run 2026-12-08 so no run since the 2026-12-09..14 window.
