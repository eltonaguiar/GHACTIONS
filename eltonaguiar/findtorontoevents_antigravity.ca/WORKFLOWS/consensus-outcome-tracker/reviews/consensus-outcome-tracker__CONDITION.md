# Review — consensus-outcome-tracker.yml (CONDITION)

- **Flagged:** CONDITION — 377 runs, timeout:29, 401:6, rate_limited:6, mid cost
- **Reviewed:** 2026-12-09

## Run evidence
- Last 10 schedule runs: all `success` (48273324857 … 48234660592)
- Last 100 runs: **100 success / 0 failure** — no active timeout/401/rate-limit failures in window

## Signature
- Historical `timeout:29 / 401:6 / rate_limited:6` counts do not reproduce in the recent window.
  The workflow was converted to the reusable `gha-scan-job.yml` and the concurrency flag was flipped
  from `cancel-in-progress: true` → `false` (comment: "was true — caused 100% cancellation"), and
  `timeout-minutes` bumped 10→15. These mitigations landed and recent runs are green.

## YAML facts
- `on.schedule`: `2/30 * * * *` + workflow_dispatch
- `uses: ./.github/workflows/gha-scan-job.yml` (reusable) — checkout → setup-python → run →
  commit/push via `safe_push.sh`; `commit-paths: cross_aggregation/data/consensus_outcomes.json`
- Concurrency: group `consensus-outcome-tracker`, `cancel-in-progress: false`
- `permissions: contents: write`; input `timeout-minutes: 15`; secrets GH_PAT / MYSQL_PASSWORD

## Classification: **RECOVERED**
The flagged timeout/401/rate-limit signatures are historical; the documented fixes
(cancel-in-progress:false + timeout bump + reusable-job push) are in place and the last
100 runs are all successful.

## Recommended hardening
- Keep `cancel-in-progress: false` (never revert — it caused the earlier 100% cancellations).
- Monitor `safe_push.sh` retries under main-branch contention; no further change required now.
