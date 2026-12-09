# Review stub — signal-engine.yml (CONDITION)

- **Repo / path:** `.github/workflows/signal-engine.yml`
- **Trigger:** schedule `39,9 * * * *` (30-min scan) + `40 2 * * *` (daily retrain) + workflow_dispatch(mode)
- **Run volume:** 388 runs, 3.5 min avg, 1,376 min total
- **CONDITION signature:** (flagged CONDITION; no rate-limit/401/timeout count supplied)

## Latest-run evidence
| Run # | Run ID | Created (UTC) | Event | Status | Conclusion |
|---|---|---|---|---|
| 7913 | 48167911650 | 2026-12-08 21:40 | schedule | completed | success |
| 7912 | 48162768132 | 2026-12-08 21:13 | schedule | completed | success |
| 7911 | 48156466896 | 2026-12-08 20:40 | schedule | completed | success |

Recent snapshot runs green.

## YAML facts
- **concurrency:** group `crypto-signal-engine-writer`, `cancel-in-progress: false`.
- **timeout-minutes:** 30 (job `signal-engine`).
- **cache:** none.
- **Auth for push/checkout:** `secrets.GH_PAT || github.token`.
- **External API calls:** `python -m crypto_signal_engine` (scan/retrain fetches market data) — no workflow-level retry; `audit_push.py` is non-fatal (`|| echo`).
- **Push:** `safe_push.sh` loop, 3 attempts, `sleep 5`.
- **Mode:** `scan` or `retrain` chosen by clock/workflow_dispatch; `Notify sandbox` on `failure()`.

## Classification: **CLEAN**
No specific rate-limit/401/timeout signature was flagged beyond the general CONDITION category, and the YAML is well-hardened (concurrency, 30-min timeout, 3-attempt push retry, non-fatal audit push). Recent runs are green. Nothing here indicates a systemic failure signature.

## Recommended hardening (optional)
- None required. (The retrain daily job is the heavier path — if it ever exceeds 30 min, separate its timeout rather than raising the 30-min scan timeout.)

## Evidence notes
- Live log confirmation blocked by invalid `gh` token (HTTP 401). Classification from cached 2026-12-08 run snapshots + YAML.
- No actionable condition signature present → CLEAN.
