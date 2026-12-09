# Review stub — signal-integrator.yml (CONDITION)

- **Repo / path:** `.github/workflows/signal-integrator.yml`
- **Trigger:** schedule `24 * * * *` (hourly) + workflow_dispatch
- **Run volume:** 192 runs, 2.4 min avg, — min total (flag: `timeout: 48`)
- **CONDITION signature:** `timeout: 48`, `rate_limited: 16`

## Latest-run evidence
| Run # | Run ID | Created (UTC) | Event | Status | Conclusion |
|---|---|---|---|---|
| 4322 | 48164993304 | 2026-12-08 21:25 | schedule | completed | success |
| 4321 | 48153785184 | 2026-12-08 20:26 | schedule | completed | success |

Recent snapshot runs green.

## YAML facts
- **concurrency:** group `signal-integrator`, `cancel-in-progress: false`.
- **timeout-minutes:** 30 (job `integrate`).
- **cache:** none.
- **Checkout:** `fetch-depth: 0`, `filter: blob:none`, `GH_PAT || github.token`.
- **External API:** `alpha_engine/isolated_signal_integrator.py` (aggregates isolated signal sources — external data/forecast feeds) with **no retry/backoff**.
- **Push:** commit then single `safe_push.sh` (no retry loop).

## Classification: **HARDEN**
`timeout: 48` (~25%) and `rate_limited: 16` (~8%) over 192 runs are high. The job already has a generous 30-min timeout, so the timeouts point to the aggregation step itself stalling on slow/rate-limited external signal sources rather than an undersized cap. The rate-limit count corroborates external-source throttling. No retry/backoff exists on the aggregator's external calls, and the push is a single attempt.

## Recommended hardening
- Add retry-with-backoff + per-source timeout inside `isolated_signal_integrator.py` so one slow/throttled source cannot stall the whole run through 30 min.
- Add the 3-attempt `safe_push.sh` loop used by sibling writer workflows.
- Reduce hourly cadence load if rate-limit exposure persists (cron comment already halved it 30→60 min; consider whether 30-min is needed).

## Evidence notes
- Live log confirmation blocked by invalid `gh` token (HTTP 401). Classification from cached 2026-12-08 run snapshots + YAML.
- ~25% timeout + rate-limit → HARDEN.
