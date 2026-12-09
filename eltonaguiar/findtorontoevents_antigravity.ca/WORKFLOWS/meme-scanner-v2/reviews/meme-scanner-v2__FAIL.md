# Review stub — `meme-scanner-v2.yml`

| field | value |
|---|---|
| workflow | `meme-scanner-v2.yml` (Meme Coin Scanner v2) |
| trigger | `schedule` (3 crons) + `workflow_dispatch` |
| runs (sweep) | 1174 |
| FAIL signature | traceback:3 |

## Run evidence
- Recent schedule runs are **green** (last 20 schedule runs all `success`, e.g. 48273936065 @ 2026-12-09).
- Only failure in window: run **48266282321** (`event=push`, branch `fix/ml-retrain-requirements-pin`, conclusion `failure`, created 2026-12-09 09:00Z). Jobs query returns `total_count=0` — the run failed before any job started (workflow-level failure, likely YAML/parse or scheduler-level), not a step traceback.
- Historical signature `traceback:3` / 1174 runs: the scan/parse steps are Python `python3 -c` blocks fed by `curl`. When the remote PHP API returns non-JSON or an error payload, the `json.load(sys.stdin)` block raises (e.g. JSONDecodeError) — swallowed by the trailing `|| echo` but still emitted as a traceback line in the log.

## YAML facts
- `timeout-minutes: 5` (job `meme-scan`).
- **No** `actions/cache` and no `cache:` key on `setup-python`.
- Concurrency: group `meme-scanner-v2-${{ github.ref }}`, `cancel-in-progress: false`.
- Almost every step is `continue-on-error: true` or piped to `|| echo ...` — failures are NOT propagated. `permissions: contents: read`.
- **Over-scheduled**: 3 crons — `6-59/10 * * * *` (fires ~96x/day), `26 */3 * * *`, `26 * * * *` → ~176 fires/day per audit (AUDIT_2026-12-09.md line 106).

## Root cause
1. **Over-scheduling** (3 crons, ~176 fires/day) is the cost driver and compounds any transient remote failure.
2. **Silent failure masking**: `continue-on-error: true` + `|| echo` on every meaningful step means real errors (API down, non-JSON responses, PHP 5xx) appear only as log tracebacks, never redden the run —  `traceback:3` records.

## Draft fix (exact changes)
- **De-duplicate crons**: keep a single `6-59/10 * * * *` scan cron and drop `26 */3 * * *` + `26 * * * *` (move "resolve" + "health check" into the same 10-min run via `if:` on command already present). Removing the redundant entries cuts ~80 fires/day.
- **Stop masking the scan**: change the "Scan meme coins" step from `... || echo "Scan output: $RESULT"` to a hard `exit 1` when the first `curl` fails AND both endpoints return non-JSON (so a genuinely dead scanner turns the run red).
- **Add pip cache**: `cache: 'pip'` on the `setup-python` step to cut the repeated `pip install` cost (not the main cost driver, but cheap).

Disposition: **fix** (reduce cadence + fail loudly). Evidence-based; no invented signatures.
