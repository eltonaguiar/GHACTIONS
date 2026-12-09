# swing_screener_daily — CONDITION (corrected)

**Final classification: CONDITION** (was HARDEN in prior F3 stub — changed, marker claim retracted)

## Retraction
Prior F3 stub claimed a concurrency merge conflict here. **FALSE on main snapshot**: targeted marker grep 2026-12-09 = 0 hits. Lines 37–40 are a live group expression + explanatory comment + literal `cancel-in-progress: false`, not conflict debris.

## Corrected YAML facts (163 lines)
- Name: `UEPS Swing Screener Daily`; cron `'11 14 * * 1-5'` + `workflow_dispatch` (runner input: ubuntu-latest/self-hosted)
- Concurrency: group `ueps-swing-screener-${{ ... 'push' ... || 'cron' }}` (dead push branch), `cancel-in-progress: false`
- Permissions: `contents: read` (read-only; no commit step); timeout 25 min; `runs-on: ${{ inputs.runner || 'ubuntu-latest' }}`
- Job `defaults.run.shell: bash` (L52–54) — Windows-runner ParserError guard, already correct as prior stub noted
- Opt-in sidecar by design (header L1–11): `alpha_engine.swing_screener_runner` existence guard (L79–88) emits `::warning::... not found — skipping (opt-in sidecar)` and sets `module_exists=false`; runner step `if: module_exists == 'true'` + `continue-on-error: true` (L93)
- coe ×3 total: runner (L93), upload (L116), pick-count summary (L145); upload + summaries `if: always()`; checkout@v6/setup-python@v6, no pip cache
- Snapshot check: `alpha_engine/swing_screener_runner.py` absent from this review snapshot (consistent with guard), script-internal behaviour unverified

## Evidence
- CSV: Q4, 6 runs, 0.0% failure, avg 3.0 min, `GREEN_VERIFIED`, coe≈3–4, cache_pip False.
- GitHub runs **unverified this pass** (403 probe 10:22Z, reset 10:44Z; stopped).
- CONDITION because a scheduled run can be green while doing nothing (module-absent warning only) — visible warning, so not SILENT; coe on runner masks real screener crashes behind summary `screener_outcome`.

## Draft fix
1. On `schedule` events, module-absent → `::error` + exit 1 once the runner ships; until then keep warning but add summary banner `NO-OP: runner module absent`.
2. Remove `continue-on-error` from runner step; gate on `steps.run_screener.outcome`.
3. Zero-row assert: if picks JSON located, assert pick list non-empty (or explicit `allow_empty` flag).
4. Pin concurrency group to literal `ueps-swing-screener-cron`.
