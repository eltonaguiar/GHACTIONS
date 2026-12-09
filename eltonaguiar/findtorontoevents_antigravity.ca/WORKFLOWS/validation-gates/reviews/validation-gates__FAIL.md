# validation-gates.yml — FAIL review stub (2026-12-09)

Batch context (given): pull_request Q4, 81 runs, timeout:236. Note: live total_count is now 147 (batch snapshot older).

## Live runs checked (gh api)
Latest 10:
- 48265899880 push completed failure 2026-12-09T08:57:51Z fix/ml-retrain-requirements-pin — PHANTOM: known 0-job conflict-marker phantom on this branch, ignore (1 line).
- 48257384679 pull_request completed success 2026-12-09T08:03:53Z fix/earnings-bulk-calendar
- 48249377335 pull_request success 2026-12-09T07:07:52Z fix/dna-none-pnl-t_7a9aee35
- 48245607758 workflow_dispatch success 2026-12-09T06:40:28Z main
- 48239625391 / 48224595178 / 48219358209 / 48216708885 / 48212638076 / 48208736470 pull_request all success 2026-12-09T01:54–05:54Z
Full-history check: per_page=100 page1 => `{"total":147,"pr_fail":0,"any_fail":2}`; page2 (47 older runs, 2026-11-22–12-01) => 0 pull_request failures, only push failures on feature branches (e.g. 46623997357 2026-12-01 audit/variant-screen-pbo-inversion) and main pushes success (45892750176 2026-11-26). **There is no PR-on-main failure to inspect in current history.**

## Latest PR job inspected (success, for timeout:236 explanation)
Job 148142365428 `PBO / CPCV / DSR Gates` success (run 48257384679). Grepped log (49KB), quoted lines:
> `fredgraph_csv failed for DTWEXBGS: FRED backend exceeded 8s timeout`
> `fredgraph_csv probe timed out after 8s for DTWEXBGS - retrying once with 30s ... before disabling the keyless backend`
> `fredgraph_csv retry failed for DTWEXBGS: FRED backend exceeded 30s timeout`
> `[WARNING] FRED_API_KEY not set - macro inputs disabled: fredgraph_csv unavailable ...; skipping FRED`
> `[WARNING] all FRED backends failed for DTWEXBGS: FRED backend exceeded 30s timeout`
No `##[error]`; pytest gates PASSED. Run wall time ~90s (08:03:53→~08:05:35Z), far under the 30m job cap.

## YAML facts (local copy)
- Triggers: pull_request to main with path filter (alpha_engine/**, anti-overfit tools/tests, this file); push to main only on `alpha_engine/data/**`; workflow_dispatch. No schedule.
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, cancel-in-progress: true.
- timeout-minutes: job 30; no step timeouts.
- Cache: setup-python pip cache.
- continue-on-error: 1 true step (non-PR anti-overfit audit, explicitly warning-masked, exits 0). PR pytest + PBO/CSCV steps are blocking (no continue-on-error).
- Push/write: none; permissions contents: read. No safe_push / safe_commit_push (correct — read-only gate).

## Root cause
FAIL classification appears to be a log-keyword artefact (`timeout:236`), not job failures: the blocking PBO step calls `money_ready_verdict()`, which probes keyless FRED (8s probe + 30s retry ≈38s) every run, logs repeated timeout warnings, then proceeds without macro inputs and passes. Actual PR gate history is clean (0 failures / 147 runs). Push-branch failures in history are a separate, old pattern (feature-branch pushes to alpha_engine/data/**), not PR gates and not schedule-on-main.

## Disposition: KEEP (minor FIX to silence waste)
Keep as blocking PR gate — it is doing its job. Draft fix (optional, reduces noise/time):
```yaml
      - name: Run PBO/CSCV gate (blocking on PR)
        if: github.event_name == 'pull_request'
        env:
          FRED_CSV_PROBE_RETRY_TIMEOUT_S: "5"   # or a no-FRED/keyless-disable flag if money_ready_verdict supports one
        run: |
          python - <<'PY'  # unchanged, except env above
```
Better in code: skip fredgraph_csv probe entirely when `FRED_API_KEY` unset instead of 8s+30s retry per series. Do not add continue-on-error to PR steps.
