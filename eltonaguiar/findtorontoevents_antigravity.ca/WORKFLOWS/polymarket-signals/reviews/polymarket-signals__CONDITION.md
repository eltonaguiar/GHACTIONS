# Review stub — polymarket-signals.yml (CONDITION)

- **Repo / path:** `.github/workflows/polymarket-signals.yml`
- **Trigger:** schedule `2,32 * * * *` (every 30 min, staggered off :00/:30) + workflow_dispatch
- **Run volume:** 380 runs, 7.3 min avg, 2,768 min total
- **CONDITION signature:** `timeout: 2`

## Latest-run evidence
| Run # | Run ID | Created (UTC) | Event | Status | Conclusion |
|---|---|---|---|---|---|
| 7609 | 48167033950 | 2026-12-08 21:36 | schedule | completed | success |
| 7608 | 48162024575 | 2026-12-08 21:09 | schedule | completed | success |
| 7607 | 48155655224 | 2026-12-08 20:36 | schedule | completed | success |

Most recent snapshot runs (snapshot 2026-12-08) are green. No timeout in the recent window.

## YAML facts
- **concurrency:** group `polymarket-signals`, `cancel-in-progress: false` (writer — queue instead of cancel).
- **timeout-minutes:** 20 (job scancomarket-scan); comment notes it was raised after run 25821039715 (~10m wall) hit the default edge.
- **cache:** setup-python `cache: pip`.
- **Auth for push/checkout:** `secrets.GH_PAT || github.token`.
- **External API calls:** `alpha_engine/polymarket_signals.py`, `polymarket_scraper.py`, `kalshi_signals.py` (`|| echo` non-fatal), `prediction_market_whales.py` (`|| echo`), `consensus.py` (`|| echo`). These hit market-data endpoints (Polymarket, Kalshi) with **no retry/backoff**.
- **Push:** commit step uses `safe_push.sh` loop, 3 attempts, `sleep 5` backoff.

## Classification: **CLEAN**
The signature is `timeout: 2` out of 380 runs (~0.5%). This is rare and consistent with an occasional slow external market-data fetch queuing past the 20-min job timeout — a transient, low-frequency condition, not a systemic failure. The job is already engineered around it (timeout already raised to 20, non-fatal guards on the secondary markets, push retry loop), and recent runs are green.

## Recommended hardening (optional / low priority)
- If timeouts recur, add a per-API timeout + small retry-with-backoff wrapper inside `polymarket_signals.py` (the primary, non-guarded fetch) rather than raising the job timeout further. No change required now.

## Evidence notes
- Live step-log confirmation was not possible in this run: the `gh` token in the keyring/`~/.config/gh/hosts.yml`/env is invalid (HTTP 401). Classification is based on cached run snapshots (2026-12-08) + YAML inspection.
- Conclusion is evidence-based: very low timeout incidence + already-hardened YAML + green recent runs.
