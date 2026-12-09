# Review stub — copy-trader-forward-test.yml (CONDITION)

- **Repo / path:** `.github/workflows/copy-trader-forward-test.yml`
- **Trigger:** schedule `32 * * * *` (every 30 min, staggered off :00–:10) + workflow_dispatch
- **Run volume:** 193 runs, 7.2 min avg, 1,384 min total
- **CONDITION signature:** `timeout: 34`

## Latest-run evidence
| Run # | Run ID | Created (UTC) | Event | Status | Conclusion |
|---|---|---|---|---|
| 4329 | 48167211157 | 2026-12-08 21:36 | schedule | completed | success |
| 4328 | 48155842733 | 2026-12-08 20:37 | schedule | completed | success |

Recent snapshot runs green.

## YAML facts
- **concurrency:** group `copy-trader-forward-test`, `cancel-in-progress: false` (changed from `true` 2026-04-19 because cancelling mid-push caused 100% cancellation).
- **timeout-minutes:** 35 (job `forward-test`); comment documents bump 25→35 (2026-04-17) after a 20:31 run consumed its budget in the push step.
- **cache:** none.
- **Auth for push/checkout:** `secrets.GH_PAT || github.token`.
- **External API:** `copy_trader_bridge` (try/except, non-fatal), `outcome_resolver.py`, two `portfolio_tracker_*` scripts — no workflow-level retry.
- **Push:** `safe_push.sh` with up to 15 attempts, 120s-capped exponential backoff, 180s git net timeout, `--deepen=150` for shallow repos (avoids the 37GB `.git` unshallow). Explicitly documents the inline-loop history (4C/0S in 12h with a 7-min push under contention) and the safe_push replacement.

## Classification: **RECOVERED**
The workflow is already heavily hardened against exactly this signature: timeout raised to 35 min, `cancel-in-progress` fixed (was causing cancellations), and the 15-attempt backoff `safe_push.sh` replaces the inline loop that caused the timeout burn. Recent runs are green. The residual 34 historical timeouts predate/coincide with these fixes.

## Recommended hardening (verify only)
- If timeouts still recur under extreme contention, the YAML's own guidance applies: reduce `safe_push.sh` retry count or introduce a merge-with-`-ours` strategy (as `audit-dashboard.yml` uses). No immediate change needed.

## Evidence notes
- Live log confirmation blocked by invalid `gh` token (HTTP 401). Classification from cached 2026-12-08 run snapshots + YAML.
- Documented tuning + applied fixes → RECOVERED.
