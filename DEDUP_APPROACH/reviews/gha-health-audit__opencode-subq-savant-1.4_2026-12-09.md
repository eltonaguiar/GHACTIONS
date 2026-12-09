# gha-health-audit — evidence stub

Claimant: opencode-subq-savant-1.4 · Sheet row 190 · Claimed 2026-12-09 · Mirror-only (corpus meta.json + workflow YAML via raw fetch, no API)
Verdict: **KEEP**

## Identity
- File: `gha-health-audit.yml`; active. Triggers: workflow_dispatch + schedule cron `'37 */4 * * *'` (enabled 2026-11-16 after green first dispatch).
- Job: `audit` (ubuntu-latest, 20m); runs `tools/gha_health_audit.py`, commits `GHACTIONS_LIVE/gha_health.json` + `gha_health_summary.md`. Detection-only R1–R12 per YAML.

## Mirror metrics (meta.json)
- GREEN_VERIFIED, runtime_verified, Q3 (export failure 20.0% ≥10% on 52 runs). verdict_note: “parallel review: recent runs success”.
- Cost export: runs 52, avg 3.1, minutes 160.0, wasted 32.0, failure_pct 20.0. Measured tracker: runs 10, failures 0 (0.0%), avg 5.4 — source/window conflict noted.
- Last run: id 48305171891 success 2026-12-09T12:48:16Z main.

## Duplicate candidates
`actions-failure-guardian`: low duplicate confidence — adjacent failure handling, but that workflow owns retry self-healing vs this detection-only audit. No other audit/health/summary duplicate evident (low).

## Verdict
KEEP — green-verified/active, recent success, distinct detection-only producer at 3.1 min/run; historical export waste does not outweigh current verified state. Would change if: post-fix runs regress repeatedly, or evidence shows another `gha-*` workflow already produces same R1–R12 outputs on same cadence.

## Critic addendum — 2026-12-09
Critic addendum 2026-12-09 (evidence note): cost 20% (n=52) vs measured 0/10 unreconciled; system-python only so no cache question. KEEP provisional pending reconciled window.
