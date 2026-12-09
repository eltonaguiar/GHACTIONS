# regime-terminal — evidence stub

Claimant: opencode-subq-savant-1.4 · Sheet row 351 (GH ACtions) · Claimed 2026-12-09 · Mirror-only (corpus meta.json + workflow YAML via raw fetch, no API)
Verdict: **KEEP**

## Identity
- File: `regime-terminal.yml`; Name: `Regime Terminal  HMM Live Scanner`
- Triggers: `schedule: cron '36,6 * * * *'` (every 30 min) + `workflow_dispatch`
- Job: `regime-scan` — runs `regime_terminal.live_regime`, then `regime_terminal.regime_bridge`; commits regime state with `SAFE_PUSH_BUDGET_SEC: '240'`.

## Mirror metrics (meta.json)
- Verdict GREEN_VERIFIED, active, Q2. Measured: runs 29, failures 4 (13.79%), avg 3.2 min.
- Cost (2026-12 export A+B): runs 389, minutes 1248.0, wasted 117.1, failure_pct 9.38, avg 3.2.
- Last run: success 2026-12-09T15:43:30Z main. verdict_note: “10 recent schedule runs all success; SAFE_PUSH_BUDGET_SEC=240 fix confirmed in yaml. P3.”

## Duplicate candidates
None evident (low confidence a duplicate exists). Producer uniquely `regime_terminal.live_regime`/`regime_bridge` writing `regime_state.json`, `active_signals.json`, `.regime_cache.json`, `alpha_engine/data/hmm_regime.json` ~30-min cadence.

## Verdict
KEEP — GREEN_VERIFIED, 10 recent schedule runs all success, low 3.2 min/run; wasted reflects volume, not current failure. Would change if: recent runs regress, or another workflow is shown producing the same outputs on same cadence.
