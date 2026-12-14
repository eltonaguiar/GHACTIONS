# PR #2255 — merged and validated (fleet review tick, 2026-12-14T08:45Z)

- **PR:** #2255 `fix(sports-clv): bind the month boundary so the credit guard stops reading lifetime spend`
- **Prior review:** `reviews/2026-12-14-pr-2255-sports-clv-month-credit-guard.md` (APPROVE, review-only)
- **Merge:** squash `d72c2503` at 2026-12-14T08:39:40Z, after all checks green
  (3/3 test shards, coverage ratchet gating, gitleaks, conflict-marker scan, f821).
- **Issue closed:** #2254

## Validation (real run, not inference)

- Dispatch run [49246278191](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49246278191),
  `workflow_dispatch`, main, **headSha = d72c2503** (equals the merge commit), success.
- Runner log from the `capture` job:
  ```
  "budget": {
    "used": 0,
    "limit": 450
  }
  in_window=0 captured=0 pinnacle_missing=0 credits=0
  ```
- Before the merge the same code path printed `"used": 589` (lifetime) against a 450 cap.

## Left open on purpose

- `sports-clv-closing-capture` has **no corpus row** (dark workflow, no `WORKFLOWS/` dir). The merge is
  therefore recorded here and in #2254 only. Creating the row is a next-pass task.
- The capture path is gated on `SPORTS_CLV_CAPTURE_ENABLED`; no repo *variable* by that name exists
  right now (`actions/variables` returns none), so the capture job runs via its default (enabled) path —
  worth confirming with the owner that the gate is intended to be a variable vs a secret/env.
