# Silent-input failures: mysql-trading-sync, dashboard-pick-trader, forward-signal-scanner
**Task:** t_83bd24c8 · **Date:** 2026-12-09 · **Audited main:** db046a7bc36 (2026-12-09T13:35Z)

## Result in one line
All three are real silent markers, but **none belongs in `masking_manifest.yaml`** — that manifest only governs workflow-level `continue-on-error`, and none of these three workflows has one. Each is fixed at its actual marker instead (3 files, 53 insertions, 2 deletions).

## Per-workflow disposition

### 1. mysql-trading-sync.yml — fail-loud on total input loss + counted warning
- Measured truth: `JSON_PICK_SOURCES` declares **151** source paths; at the audited main sha **36 files (29 active + 7 closed) do not exist in the tree**. Missing files are therefore structural, not a defect — the card's "7x" was a partial log sample; the real per-run count is 36.
- What was wrong: each absence printed only `File not found, skipping: <name>` at info level; if *every* source disappeared the script printed "No picks to sync" and exited **0** — a green sync that wrote nothing.
- Fix (`alpha_engine/mysql_trading_sync.py`): track absences in `MISSING_PICK_FILES`, emit one `::warning::` summary naming them, and return **1** with `::error::` when zero picks load *because* inputs are missing.
- Verified: `sync()` with 2 ghost sources → `::warning::…4 declared pick-source file(s) absent…` then `::error::no picks loaded…` and **rc=1**.

### 2. dashboard-pick-trader.yml — fail at the fetch, not one step later
- Correction to the card: the trader is **already fail-loud** — `alpha_engine/dashboard_pick_trader.py` L145-148 emits `::error::` and raises `SystemExit(1)` when the payload is absent. Since the latest run is green (48305302694, 12:47Z, head fe706f44), the fetch must have succeeded.
- Remaining defect: the workflow's `curl … || echo "::warning::…"` swallows the reason and would also accept a truncated/empty 200 response until the Python step fails with a generic message.
- Fix: `curl … || { echo "::error::…"; exit 1; }` plus `test -s` non-empty assertion.
- Verified: `bash -n` clean; live payload HTTP **200**, `Content-Length: 41,101,789`, `Last-Modified: 13:34:54Z`.

### 3. forward-signal-scanner.yml — name every skip; 0-loaded is fatal
- Measured truth: `TIER1_STRATEGIES` has **181** entries and **15** point at files not in this checkout (11 × `incubator/agents/claude_code_01/crypto_leap_*_v1.py`, 4 × `baby_strategies/vt_*.py`). Those 15 are exactly the per-run `SKIP — could not load` lines, which named neither class nor file.
- Fix (`incubator/backtest_team/forward_signal_scanner.py`): skip line now carries class + path; one `::warning::` summarizes `skipped N/181`; loading **0** strategies raises `SystemExit(1)` with `::error::`.
- Verified: single ghost entry → warning `skipped 1/1 registered strategies: GhostStrategy (…)` then `SYSTEMEXIT 1`; empty registry → `SYSTEMEXIT 1`; full registry reports 181.


## Sub-finding measured while fixing mysql-trading-sync
Of the 36 absent source files at main@ecd1f7bc, **7 are matched by `.gitignore:326` (`**/data/active_picks.json`)** — `git check-ignore --stdin` flags e.g. `ml_consensus/data/active_picks.json`, `ml_crypto_predictor/enhanced_models/live_picks/active_picks.json`, `deploy_riseoftheclaw/riseoftheclaw/data/active_picks.json`, `claude_gainer_ml/tracker/short_term_closed.json`. Those can never appear in a CI checkout even when a producer writes them; the other 29 are simply not produced/committed. The new `::warning::` names them per run, so the ignored subset stops being invisible. (Matches the peer note `notes/2026-12-09/hermes-missing-file-rootcause-active-picks`, whose .gitignore claim I re-verified with `git check-ignore`.)

## Why the manifest was not used
`scripts/lint_workflow_masking.py` reads `masking_manifest.yaml` only for files containing `continue-on-error: true`. These three have **0** such lines. On the patched tree the linter reports: **71 workflows with continue-on-error; 29 silent (29 baselined, 0 NEW)** — unchanged, so nothing was baseline-laundered.

## Verification ledger (all run this tick)
- `python -m py_compile` on both .py files → COMPILE_OK.
- PyYAML `safe_load` on all 3 workflows → jobs/steps parse (6 / 7 / 6 steps).
- `bash -n` on the patched fetch step → BASH_SYNTAX_OK.
- `scripts/lint_workflow_masking.py` → 0 NEW silent maskers.
- Unit probes for both run-time guards (above), each with real exit codes.
- Live-run existence/status via public API: 48307218154 success (head ecd1f7bc), 48305302694 success (fe706f44), 48305852016 success (dfdb8600).

## Where the change is
Not pushed (standing rule for this run). Local branch **fix/silent-failure-dispositions-20261209** at **9dc36de2161**, worktree `C:/Users/zerou/AppData/Local/hermes/cache/scratch/wt_t_83bd24c8`. Applicable patch: `t83bd24c8-silent-input-failures.patch` (same folder).

## Validating run
No new run id exists because nothing was pushed. The evidence run ids are the three green runs above; the guards were validated by direct execution (exit codes quoted), not by prose.
