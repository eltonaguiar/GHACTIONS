# torontoevent-algorithm-refresh — CONDITION (corrected)

**Final classification: CONDITION** (unchanged; prior C7 = CLEAN, retained as prior claim)

## Run signature
- Prior stub (unverified this pass): latest schedule main 47641426488 success 2026-12-06T11:00:18Z; prior 46255034583 success 2026-11-29.
- This pass: GitHub 403 rate-limit 10:22Z (reset 10:44Z) — **runs unverified**.

## Corrected YAML facts (147 lines) — prior stub facts confirmed
- Cron `'58 10 * * 0'` (Sun 10:58 UTC) + workflow_dispatch; concurrency workflow-ref, `cancel-in-progress: false`; permissions `contents: write`
- Job timeout 30 min (L19); backtester step timeout 10 min (L42); no coe, no retries key, no pip cache
- Missing-script guard (L40): `::warning title=missing-script::... lost in 2026-05-23 history strip ... Skipping backtest` — scheduled run goes green while backtest is skipped if `STOCKS/competition/run_competition.py` absent; missing-results guard likewise warns and keeps existing slim JSON (L47)
- Commit: 3-attempt loop calling `safe_push.sh` + `sleep 5` (L103–107); FTP deploy own step with host-guard asserts, `ssl:verify-certificate no`, `net:timeout 30`, creds-absent → warning + exit 0 (L116–119)

## Evidence
- CSV: Q4, 1 run, 2.0 min, 0.0% failure, `GREEN_VERIFIED`, coe=0 — consistent with either a real refresh or a guarded skip; log check unverified.
- Prior C7 CLEAN rationale stands on YAML; CONDITION retained only until latest schedule log confirms the backtester actually ran (no missing-script warning).

## Draft fix
- No hardening required if log confirms backtest ran. Optional: on `schedule` events, missing-script guard → `::error` (keep warning-only on dispatch) so a stripped script cannot silently no-op weekly refreshes; watch 10-min step timeout if script grows.
