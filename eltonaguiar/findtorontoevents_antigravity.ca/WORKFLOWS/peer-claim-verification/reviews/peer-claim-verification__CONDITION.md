# peer-claim-verification — HARDEN

## Run signatures (latest 5)
| run_id | event | status | conclusion | created_at | head_branch |
|--------|-------|--------|------------|------------|-------------|
| 48266552967 | push | completed | failure | 2026-12-09T09:01:49Z | fix/ml-retrain-requirements-pin |
| 47766262727 | schedule | completed | success | 2026-12-07T06:45:11Z | main |
| 46368722473 | schedule | completed | success | 2026-11-30T06:46:17Z | main |
| 45783287676 | workflow_dispatch | completed | success | 2026-11-26T08:27:18Z | main |
| 45767034618 | workflow_dispatch | completed | success | 2026-11-26T06:16:16Z | verify/self-hosted-routing |

## YAML facts
- **Trigger**: schedule `18 6 * * 1` (Mondays 06:18 UTC) + workflow_dispatch
- **permissions**: contents: write, pull-requests: read
- **concurrency**: group `peer-claim-verification`, cancel-in-progress: false
- **timeout-minutes**: 10 (job level)
- **cache**: none configured
- **retries**: none configured
- **continue-on-error**: not set explicitly, but step 115 `::warning::` annotations are non-fatal
- **jobs**: `verify` on ubuntu-latest; checkout main with fetch-depth:0 + sparse; also checks out eltonaguiar/antigravity_review_Nov192026 review repo
- **key steps**: `tools/verify_peer_claims.py` with --remote-map; python3 summarise; commit report + JSON [skip ci]

## Classification: HARDEN
- Q4 1 run had **rate_limited:1** (1 out of 1 run) — likely API throttling on gh.token or external service
- Schedule run on main succeeds but may be rate-limited on gh API calls; the review repo checkout (eltonaguiar/antigravity_review_Nov192026) is a single point of failure for claim verification
- Missing `continue-on-error` means a failure in verify step (e.g. rate-limited external API) would mark the whole job red
- **Hardening draft**: add `continue-on-error: true` to the Run verification step; add `if: failure()` to the Summarise step so warnings accumulate without failing; add retry logic or gh token rotation for rate_limited errors

## Hardening draft notes
- Rate limiting on github token or review repo API is the primary concern
- Consider adding `retry` or `if:` guards around the python3 verify step