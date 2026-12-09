# Review stub — strategy-funnel-hourly.yml (CONDITION)

- **Repo / path:** `.github/workflows/strategy-funnel-hourly.yml`
- **Trigger:** schedule `31 * * * *` (hourly, offset from :45) + workflow_dispatch
- **Run volume:** 192 runs, 2.4 min avg, — min total (flag: `timeout: 48`)
- **CONDITION signature:** `timeout: 48`, `rate_limited: 19`

## Latest-run evidence
| Run # | Run ID | Created (UTC) | Event | Status | Conclusion |
|---|---|---|---|---|
| 4323 | 48166387194 | 2026-12-08 21:32 | schedule | completed | success |
| 4322 | 48155039758 | 2026-12-08 20:33 | schedule | completed | success |

Recent snapshot runs green.

## YAML facts
- **concurrency:** group `auto-commit-main-strategy-funnel-hourly`, `cancel-in-progress: false`.
- **timeout-minutes:** 20 (job `refresh`).
- **cache:** none.
- **Checkout:** `fetch-depth: 0`, `filter: blob:none`, `GH_PAT || github.token`.
- **External API:** single heavy Python step runs multiple `pymysql` queries against MySQL `ejaguiar1_stocks` (`strategy_summary`, `pick_funnel_views`, `edge_discovery`, `view_definition_catalog`) and writes `strategy_funnel_data.json`. DB connection/query has **no retry/backoff**; a MySQL grant/connection failure aborts.
- **Push:** commit then single `safe_push.sh` with `TOKEN_FOR_PUSH: GH_PAT || github.token`.

## Classification: **HARDEN**
`timeout: 48` (~25%) and `rate_limited: 19` (~10%) over 192 runs are high. The job is a dense sequence of unguarded MySQL queries; a slow/locked query set (or a DB connection that stalls) can carry the run past the 20-min timeout, and the rate-limit count suggests DB connection/server throttling under hourly load. No retry exists on the database access, and the push is a single attempt.

## Recommended hardening
- Add per-query timeouts and retry-with-backoff around the `pymysql` connection/queries; consider reusing a single connection (it already does) and limiting/splitting the heaviest query.
- Verify MySQL `max_connections`/grant limits — `rate_limited: 19` points at connection-level throttling; a pooled/reused connection reduces openings.
- Add the 3-attempt `safe_push.sh` loop on the commit step.

## Evidence notes
- Live log confirmation blocked by invalid `gh` token (HTTP 401). Classification from cached 2026-12-08 run snapshots + YAML.
- ~25% timeout + rate-limit → HARDEN.
