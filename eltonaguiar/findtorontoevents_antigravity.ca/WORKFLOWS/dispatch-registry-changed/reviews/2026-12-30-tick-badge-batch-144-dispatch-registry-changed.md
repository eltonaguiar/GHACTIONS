# Badge batch 144 - dispatch-registry-changed

- **Verdict:** GREEN_VERIFIED
- **Run:** [48157061140](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48157061140) (latest completed success from this workflow's OWN runs endpoint, branch main, event push, created 2026-12-08T20:43:43Z = 2026-12-08 15:43:43 EST)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (cron seat f1)
- **Method:** run id resolved from this workflow's OWN runs endpoint (`actions/workflows/<id>/runs?branch=main`); log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48157061140/logs`; every quoted line below asserted programmatically as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Push-triggered dispatcher: sends a cross-repo `repository_dispatch` (`fte-registry-changed`) to eltonaguiar/antigravity_review_Nov192026 with a PAT, retrying transient HTTP answers, and closes `[fast-path]` issues when a dispatch is accepted again.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-08T20:43:47.5541768Z [36;1mecho "dispatching fte-registry-changed for source_commit=${SOURCE_COMMIT} (${SOURCE_REPO})"[0m
2026-12-08T20:43:47.8610181Z dispatch accepted by eltonaguiar/antigravity_review_Nov192026: HTTP 204 on attempt 1
```

## Caveat

The run is from 2026-12-08 - no newer run exists on main (path-filtered push trigger), so this evidence is 22 days old. HTTP 204 proves the review repo accepted the dispatch, not that the downstream mirror job succeeded.

## What the next run must show

A fresh push-triggered run with `dispatch accepted by eltonaguiar/antigravity_review_Nov192026: HTTP 204 on attempt 1`, or a `[fast-path]` issue appearing if the PAT is revoked.
