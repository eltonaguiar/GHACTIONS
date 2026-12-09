# Review stub — poc-picks-checkpoint.yml

Workflow: `POC Picks Checkpoint (2-week reminder)`
File: `.github/workflows/poc-picks-checkpoint.yml`
Severity per sweep: **FAIL** (schedule Q? — 0 runs in lookback; signatures `traceback`, `module_not_found`)

## Runs (evidence)

All **5** retained runs succeeded (`total_count = 5`):

| run | conclusion | date (UTC) | event | branch |
|-----|-----------|-----------|-------|--------|
| 5 (id 45783318792) | success | 2026-11-26 08:27 | workflow_dispatch | main |
| 4 (id 45750318694) | success | 2026-11-26 03:39 | workflow_dispatch | main |
| 3 (id 45743166461) | success | 2026-11-26 02:33 | workflow_dispatch | main |
| 2 (id 29780107396) | success | 2026-07-20 21:25 | schedule | main |
| 1 (id 29661390810) | success | 2026-07-18 21:19 | schedule | main |

The API retains **no failing run** for this workflow — the sweep's `traceback`/`module_not_found` flags are not reproducible from the live run history (likely from historical/pre-merge evidence). The July schedule runs and the Nov 26 manual dispatches all completed green (e.g. run 5 job `checkpoint`, all 9 steps success).

## YAML facts

- Triggers: originally two **dated** crons (`18 21 18 7 *`, `18 21 20 7 *` — July-2026-only). Current `main` (2026-12-08 schedule hygiene) **retired the crons** → `workflow_dispatch` only; the resolver is idempotent so it can be re-run manually.
- `concurrency.group: poc-picks-checkpoint`, `cancel-in-progress: false`.
- `permissions: contents: write`; `timeout-minutes: 30`.
- `setup-python` 3.12; `env PYTHONPATH: ${{ github.workspace }}`; deps `pymysql yfinance pandas`.
- Commit via `.github/scripts/safe_push.sh`.
- Note: the `fix/ml-retrain-requirements-pin` copy (ce4e7c97) also contains unresolved merge-conflict markers, but it was never triggered as a run.

## Root cause

No active failure. The workflow's dated triggers have passed; it is effectively dormant/manual-only. The sweep flag likely derives from pre-merge/development logs, not a current production failure.

## Draft fix / disposition

- **Decommission or keep-as-manual:** the POC measurement window (July 2026) is over; the crons are already retired. Recommend disabling (`.disabled`) or leaving as manual-dispatch-only tooling to avoid dead-code confusion.
- If kept, add an explicit guard (e.g. require a `poc_id` input) so it can't be silently mis-triggered.
- Ensure `DB_PASSWORDS_JSON`/DB secrets are present when manually re-run.

Disposition: **reduce/disable** — no production FAIL; dormant workflow should be retired or manual-only.
