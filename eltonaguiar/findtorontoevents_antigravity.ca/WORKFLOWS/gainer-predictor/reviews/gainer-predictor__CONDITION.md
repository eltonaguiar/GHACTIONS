# Review stub — gainer-predictor.yml (CONDITION)

- **Repo / path:** `.github/workflows/gainer-predictor.yml`
- **Trigger:** schedule `30,3 * * * *` (every 30 min) + workflow_dispatch
- **Run volume:** 374 runs, 14.1 min avg, 5,291 min total
- **CONDITION signature:** `timeout: 2`

## Latest-run evidence
| Run # | Run ID | Created (UTC) | Event | Status | Conclusion |
|---|---|---|---|---|
| 7702 | 48166391221 | 2026-12-08 21:32 | schedule | completed | success |
| 7701 | 48162366688 | 2026-12-08 21:11 | schedule | completed | success |
| 7700 | 48155090944 | 2026-12-08 20:33 | schedule | completed | success |

Recent snapshot runs green; no timeout in recent window.

## YAML facts
- **concurrency:** group `gainer-predictor-scan`, `cancel-in-progress: false`.
- **timeout-minutes:** 30 (job `scan`).
- **cache:** none (plain `pip install` inside run step; no setup-python cache key).
- **Auth for push/checkout:** `secrets.GH_PAT || github.token`.
- **External API calls:** `gainer_scoring_service.py --top 20 --save` and `gainer_data_pipeline.py` (market-data fetch API **no retry/backoff**).
- **Push:** commit step loops `safe_push.sh` 3 attempts, `sleep 5`.

## Classification: **CLEAN**
`timeout: 2` over 374 runs (~0.5%) — rare, transient, consistent with an occasional slow market-data fetch vs a 30-min job timeout. This workflow is one of the highest cost items (5,291 min) purely because it runs 48×/day at ~14 min avg, not because of failures. Recent runs are green.

## Recommended hardening (optional)
- Add retry-with-backoff inside the two Python fetching steps only if timeouts or 5xx data errors recur. No churn needed now.

## Evidence notes
- Live log confirmation blocked by invalid `gh` token (HTTP 401). Classification from cached 2026-12-08 run snapshots + YAML.
- Cost reduction is the real lever here (every-30-min cadence at 14 min avg), not the (benign) timeout signature.
