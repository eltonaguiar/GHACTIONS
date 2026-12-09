# gha-quality-framework — evidence stub

Claimant: opencode-subq-savant-1.4 · Sheet row 192 · Claimed 2026-12-09 · Mirror-only (corpus meta.json + workflow YAML via raw fetch, no API)
Verdict: **NEEDS-OWNER**

## Identity
- File: `.github/workflows/gha-quality-framework.yml` (found on main). Triggers: schedule + workflow_dispatch; cron `'13 */6 * * *'`.
- Job: `quality` (ubuntu-latest, 15-min timeout). Purpose per YAML: structural Q1–Q10 checks of workflow YAMLs via `tools/gha_quality_framework.py`; explicitly complements `gha-health-audit.yml` (R1–R12 runtime health); self-commits `GHACTIONS_LIVE/gha_quality.{json,md}` via `safe_push.sh`.

## Mirror metrics (meta.json)
- GREEN_VERIFIED (“gh jobs: quality=success, steps_failed=0, gh log 1024 lines, ##[error]=0”), runtime_verified, Q3.
- Cost export: runs 52, failure_pct 68.75, minutes 56.0, avg 1.1, wasted 38.5. Measured: runs 7, failures 3 (42.86%), avg 1.09.
- Last run: id 48301787954 success 2026-12-09T12:28:27Z main.

## Duplicate candidates
None evident as true duplicate. Low-confidence adjacency only: `gha-health-audit` (runtime R1–R12 vs this static Q1–Q10; staggered crons/concurrency per YAML).

## Verdict
KEEP — cheap (1.1 min/run), last green/verified, unique structural-gate purpose not shown duplicated. Would change if: failures prove infra/report-push noise rather than intended new-violation gate, or health-audit absorbs Q1–Q10.

## Critic addendum — 2026-12-09
Critic flip 2026-12-09: cost export failure_pct 68.75 on n=52 (measured 3/7) — KEEP rested on one green run and an unproved infra-noise excuse that the original Would-change clause required. Needs owner triage of failure mode before KEEP can stand.
