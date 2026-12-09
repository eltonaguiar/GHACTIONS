# Review stub — stocksunify2-ledger-port.yml (SUSPECT)

**State:** Schedule green on latest sample; Q4 sweep flagged low-tail (6 runs, 22 min, `failed_step:1`).

## Evidence (2026-12-09, per_page=3, total_count=7)
- `48266144542` push failure 2026-12-09T08:59:26Z on `fix/ml-retrain-requirements-pin` — 0-job phantom, ignored.
- `48165250113` schedule success 2026-12-08T21:26:41Z on `main`.
- `47923060488` schedule success 2026-12-07T21:27:14Z on `main`.
- No schedule failure on `main` in sample → no job-log grep taken (lean rule).

## YAML facts
- `on`: schedule `24 21 * * 1-5`, `workflow_dispatch`; no push trigger in YAML (push run above is the phantom/branch artefact, not a declared trigger).
- Job `generate-ledger`: `timeout-minutes: 30`, contents:write, Node 20, concurrency `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false`; writes `data/v2/` + `data/daily-stocks.json` (consumed by `stocksunify2-pull.yml`).

## Disposition: KEEP
Only 7 total runs ever; latest 2 main schedules green. No action while downstream pull consumes the ledger successfully.
