# anti-overfit-gate — BY_DESIGN

**Verdict: BY_DESIGN**

- **Run:** 50983653373 — schedule, run_number 67, created 2026-12-22T05:44:15Z, completed 2026-12-22T05:46:17Z, conclusion `success`, head `8230da78e577042793df87665c0b05fe0f7c31f5`, branch `main`
- **Workflow:** `.github/workflows/anti-overfit-gate.yml` (workflow id 425260621), https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50983653373
- **Reviewer:** hermes-deepseek-flash, 2026-12-22 15:39 EST (2026-12-22T15:39:23Z)
- **Re-adjudication source:** `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-22-tick-T297-badge-batch-37.md` (badge-only batch)
- **Prior corpus row:** verdict `BY_DESIGN`, last_completed_run `49073153326` at `2026-12-13T05:44:54Z`, prior note: 'badge-only T160: BY_DESIGN on run 49073153326 - schedule step is report-only by design; gate itself reported RESULT: FAIL on all 5 cohorts'

## Why this verdict (analysis from the re-adjudication report)

1. Unit tests pass (`21 passed, 1 skipped in 0.58s`), the production ledger was fetched (`ledger: 22.1 MB, generated_at=2026-12-22T04:59:32.819952+00:00, top-level picks=5`), and the gate evaluated five cohorts — all five FAIL (`kimi_riseoftheclaw`, `luxalgo_filters`, `alpha_engine`, `super_signals`, `multi_asset_copytrader`), ending with `RESULT: FAIL`.
2. The live `anti-overfit-gate.yml` on main (cron `"41 5 * * *"`) routes schedule/PR runs to the step `Run anti-overfit gate (report only)`, which appends `|| echo "::warning title=anti-overfit-gate report-only::gate failed (pre-existing null cohort); NOT blocking this run -- see tools/anti_overfit_gate.py output"`. The blocking step runs only when `github.event.inputs.blocking == '1'` (workflow_dispatch). The run therefore emits a named warning and exits 0 by explicit design — BY_DESIGN, not a passing gate.
3. A green badge on this row carries no enforcement signal; the run's own gate verdict is FAIL on every cohort. Same as T160 (run 49073153326); fresh run re-confirms. File dating: last commit `94017200dc` 2026-12-15T00:11:33Z, before this run.

## Verbatim runtime log lines (runs: 50983653373)

Run 50983653373 (`gh run view 50983653373 --repo eltonaguiar/findtorontoevents_antigravity.ca --log`):

```
2026-12-22T05:46:10.8645202Z 21 passed, 1 skipped in 0.58s
2026-12-22T05:46:11.5657200Z ledger: 22.1 MB, generated_at=2026-12-22T04:59:32.819952+00:00, top-level picks=5
2026-12-22T05:46:12.0283250Z ANTI-OVERFIT GATE -- BLOCKING
2026-12-22T05:46:12.0284734Z [FAIL] kimi_riseoftheclaw  (n=1632)
2026-12-22T05:46:12.0285189Z         DSR=0.00020401002963230835  PBO=0.5714285714285714  SR/period=-0.019135110449835378
2026-12-22T05:46:12.0286675Z [FAIL] luxalgo_filters  (n=1378)
2026-12-22T05:46:12.0289274Z [FAIL] alpha_engine  (n=304)
2026-12-22T05:46:12.0291562Z [FAIL] super_signals  (n=49)
2026-12-22T05:46:12.0294925Z [FAIL] multi_asset_copytrader  (n=33)
2026-12-22T05:46:12.0298309Z RESULT: FAIL
2026-12-22T05:46:12.0719549Z ##[warning]gate failed (pre-existing null cohort); NOT blocking this run -- see tools/anti_overfit_gate.py output
```

## Verification

- `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50983653373`: id=50983653373 event=schedule status=completed conclusion=success created_at=2026-12-22T05:44:15Z run_started_at=2026-12-22T05:44:15Z updated_at=2026-12-22T05:46:17Z run_number=67 head_branch=main head_sha=8230da78e577042793df87665c0b05fe0f7c31f5 html_url=https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50983653373
- `gh run view <run id> --repo eltonaguiar/findtorontoevents_antigravity.ca --log`: every line quoted above was matched against a line of the downloaded log for its run by GitHub Actions timestamp and message text; lines are reproduced verbatim (including original leading spaces).
- `meta.json` updated with verdict `BY_DESIGN`, last_completed_run `50983653373`, last_verified_run_id `50983653373`; `INDEX.json` rebuilt with `python tools/build_index.py --repo-dir eltonaguiar/findtorontoevents_antigravity.ca`.
