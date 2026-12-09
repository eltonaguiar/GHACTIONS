# self_optimizing_trading — evidence stub

Claimant: opencode-subq-savant-1.4 · Sheet row 368 · Claimed 2026-12-09 · Mirror-only (corpus meta.json + workflow YAML via raw fetch, no API)
Verdict: **KEEP**

## Identity
- File: `self_optimizing_trading.yml`; Name: `Self-Optimizing Trading Bot - Auto-Validates & Tweaks`
- Triggers: `schedule: cron '13 */4 * * *'` + push[main] on `self_optimizing_bot.py`/this file + `workflow_dispatch`. Job: `trade`.

## Mirror metrics (meta.json)
- GREEN_VERIFIED, runtime_verified, STABLE; verdict_note: “parallel review: recent runs success”, Q3.
- Cost export: runs 58, minutes 176.0, avg 3.0, failure_pct 28.57, wasted 50.3. Measured: runs 11, failures 0 (0.0%), avg 2.85.
- Last run: id 48301938129 success 2026-12-09T12:31:23Z main.

## Duplicate candidates
None evident (low confidence). Distinct producer `self_optimizing_bot.py`, single `trade` job, 4-hourly, self-validating purpose; no other slug named in meta.

## Verdict
KEEP — recent measured runs clean (0/11), last success, ~3 min/run, distinct producer; historical 28.57% failure/wasted superseded. Would change if: 28.57% failure recurs, bot outputs found unused/superseded, or concrete duplicate producer evidenced.

## Critic addendum — 2026-12-09
Critic addendum 2026-12-09 (evidence note): has actions/cache@v6 pip path already; cost-window 28.57% vs measured 0/11 unreconciled — treat KEEP as provisional pending larger measured window.
