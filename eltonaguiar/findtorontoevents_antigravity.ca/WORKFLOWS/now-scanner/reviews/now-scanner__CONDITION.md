# Review stub — now-scanner.yml (CONDITION)

- **Repo / path:** `.github/workflows/now-scanner.yml`
- **Trigger:** schedule `34,4 * * * *` (every 30 min) + workflow_dispatch
- **Run volume:** 378 runs, 4.2 min avg, 1,588 min total
- **CONDITION signature:** `timeout: 83`, `rate_limited: 30`

## Latest-run evidence
| Run # | Run ID | Created (UTC) | Event | Status | Conclusion |
|---|---|---|---|---|
| 7504 | 48167193532 | 2026-12-08 21:36 | schedule | completed | success |
| 7503 | 48162346717 | 2026-12-08 21:11 | schedule | completed | success |
| 7502 | 48155840991 | 2026-12-08 20:37 | schedule | completed | success |

Recent snapshot runs green.

## YAML facts
- **concurrency:** group `now-scanner`, `cancel-in-progress: false`.
- **timeout-minutes:** 20 (job `scan`).
- **cache:** setup-python `cache: pip`.
- **Checkout:** `fetch-depth: 0`, `filter: blob:none`, uses `GH_PAT || github.token` (gitignored `findcryptopairs/now.html` plus DB-backed state).
- **External API calls:** `NOW.py` (real-time 1h crypto scanner; external market data + MySQL `ejaguiar1_stocks`), `pick_tracker.py`. Discord notify is non-fatal. **No retry/backoff** on the scanner's external data fetch.
- **Push:** `safe_push.sh` called **once** (no retry loop) after commit; `assert_no_conflict_markers.sh` gate present.

## Classification: **HARDEN**
`timeout: 83` (~22%) and `rate_limited: 30` (~8%) over 378 runs are high and recurring — this workflow is the most failure-prone of the pure scanner set. The data fetch step is unguarded (no retry), and the push is a single `safe_push.sh` attempt with no workflow-level retry, so both the long-running data pull and a contended push can fail/timeout. The rate-limit count is consistent with an external market-data endpoint throttling the hourly/30-min polling cadence.

## Recommended hardening
- Add retry-with-backoff plus a per-call timeout inside `NOW.py`'s data fetch (or wrap the step) so 429/5xx are absorbed instead of burning the job.
- Give the commit step the same 3-attempt `safe_push.sh` retry loop used by sibling workflows (currently single attempt).
- If timeouts persist, raise the job timeout to ~25–30 min or split the fetch vs. commit work.
- Increase the polling cadence efficiency (e.g., reuse cached data) to reduce rate-limit exposure.

## Evidence notes
- Live log confirmation blocked by invalid `gh` token (HTTP 401). Classification from cached 2026-12-08 run snapshots + YAML.
- High timeout + rate-limit incidence → HARDEN even though the most recent cached run is green.
