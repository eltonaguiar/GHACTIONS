# portfolio-trackers — evidence stub

Claimant: opencode-subq-savant-1.4 · Sheet row 327 · Claimed 2026-12-09 · Mirror-only (corpus meta.json + workflow YAML via raw fetch, no API)
Verdict: **KEEP**

## Identity
- File: `portfolio-trackers.yml`; Name: `Portfolio Trackers (Real Money + Theory)`
- Triggers: schedule cron `"48 * * * *"` (# Every hour at :15) + workflow_dispatch. Job: `track` (15m timeout).
- Producers: `alpha_engine.real_money_tracker`, `alpha_engine.portfolio_theories`, `tools/build_theory_tracker_sidecar.py`; commits real-money/theory JSON + `audit_dashboard/data/theory_tracker.json`.

## Mirror metrics (meta.json)
- GREEN_VERIFIED, verdict_note “in-parent batch review”, Q2.
- Cost export: runs 195, avg 3.5, failure_pct 4.17, minutes 681.0, wasted 28.4. Measured: runs 22, failures 1 (4.55%), avg 3.49.
- Last run: success 2026-12-09T15:54:40Z main.

## Duplicate candidates
None evident (medium confidence) from name+cron+meta only; distinctive hourly real-money/theory JSON outputs.

## Verdict
KEEP — verified green, low failure rate, low wasted (28.4/681.0), distinctive outputs. Would change if: another workflow shown producing same real-money/theory JSON sidecars, or failures/wasted spike materially.

## Critic addendum — 2026-12-09
Critic addendum 2026-12-09 (false-success risk): real_money_tracker and theory steps end with || echo "::warning::...failed" — main side-effects masked, commit proceeds. Verdict stays KEEP with flag.
