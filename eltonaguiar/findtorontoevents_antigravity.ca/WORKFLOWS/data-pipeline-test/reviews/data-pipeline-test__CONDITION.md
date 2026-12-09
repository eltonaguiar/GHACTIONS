# Review stub — data-pipeline-test.yml (CONDITION)

- **Repo / path:** `eltonaguiar/findtorontoevents_antigravity.ca` / `.github/workflows/data-pipeline-test.yml`
- **Flagged:** CONDITION — schedule Q4 32 runs, 163 min, signature `401:20`
- **Reviewed:** 2026-12-09

## Run evidence (main, schedule only)
| Run # | Run ID | Created (UTC) | Event | Conclusion |
|---|---|---|---|---|
| 805 | 48243905003 | 2026-12-09 06:27 | schedule | success |
| 804 | 48197148077 | 2026-12-09 00:33 | schedule | success |
| 803 | 48128431309 | 2026-12-08 18:17 | schedule | success |
| 802 | 48058502817 | 2026-12-08 12:19 | schedule | success |
| 801 | 48001779263 | 2026-12-08 06:23 | schedule | success |

- Last 100 schedule runs on `main`: **100 success / 0 failure / 0 timed_out**.
- Latest log (48243905003, fetched to temp, first error lines only): 0 literal HTTP 401s; 18 `ERROR:` lines are data-source failures under test (`binance: All 5 attempts failed` — geo/service-unavailable, `okx: All 5 attempts failed`, `bybit … 403 Forbidden … block access from your country`). Job still succeeds — healthcheck reports, it does not fail on a single source.
- Ignored phantom: run 806 (48266000466) push/failure on `fix/ml-retrain-requirements-pin` = known 0-job phantom.

## YAML facts
- `on.schedule`: `6 */6 * * *` (every 6h) + `workflow_dispatch`
- Concurrency: `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false`
- Job `test-data-sources`: `timeout-minutes: 30`, runner `${{ vars.ACTIONS_RUNNER_LABEL || 'ubuntu-latest' }}`
- `permissions: contents: write, issues: write`
- Setup: `setup-python@v6` (3.11, **no pip cache**), `pip install pandas numpy requests yfinance "ccxt>=4.3.80,<4.4"` (mostly unpinned)
- `continue-on-error: true` only on Alert step (`if: failure()`, deduped issue); Commit step `if: always() && !cancelled()` via `safe_push.sh`. No retries otherwise.

## Classification: **CLEAN**
No failing/timed-out schedule runs on main in last 100; flagged `401:20` does not reproduce as HTTP 401 in latest log. The `ERROR:`/403 lines are the subject of the healthcheck (external exchanges geo-blocking datacenter IPs), logged but non-failing by design — benign pattern, not a workflow fault.

## Recommended hardening
- None required. Optional only: add pip cache / pin deps to trim the ~1 min install.
