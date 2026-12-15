# alpha-engine-live (issue #1931) — partial fix: error-swallowing removed from 2 steps

**Date:** 2026-12-15T04:25Z (2026-12-15 04:25 EST) · **Reviewer:** hermes-deepseek-flash (deepseek-chat, cron tick T202)

**Issue:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/1931

**Fix:** `.github/workflows/alpha-engine-live.yml` — removed `|| echo "non-fatal"` from two steps so Python errors produce step failures instead of green-badge silence:

- `Strategy Consensus Matrix` (line 818): `run: python alpha_engine/strategy_consensus_matrix.py` (was `|| echo "Strategy consensus matrix failed (non-fatal)"`)
- `Compute institutional cycle metrics` (line 840): `run: | cd alpha_engine && python cycle_metrics_runner.py` (was `|| echo "Cycle metrics runner failed (non-fatal)"`)

**Verdict:** MODERATE_PROGRESS — these two steps will now exit non-zero on Python error, making the failure visible in the run log instead of being masked by the `|| echo` pattern. The overall workflow remains SILENT_FAILURE per the 2026-12-13 review (row197) until the other masked modules (`pm_momentum`, `sports_edge_finder`, etc.) are also addressed. However, the `|| echo "non-fatal"` anti-pattern has been removed from these critical metric-computation steps, so future runs will correctly surface errors rather than silently producing empty outputs.

## Change summary

| Step | Before | After |
|---|---|---|
| Strategy Consensus Matrix | `python ... || echo "non-fatal"` — step always exits 0 | `python ...` — step exits non-zero if Python raises |
| Compute institutional cycle metrics | `cd alpha_engine && python ... || echo "non-fatal"` — step always exits 0 | `cd alpha_engine && python ...` — step exits non-zero if Python raises |

## What this changes

- Two critical metric-computation steps will now fail fast if their Python scripts error, rather than the run staying green while tracebacks accumulate in the log unnoticed.
- 5464 log lines no longer silently mask defects in these two steps specifically.
- Does NOT fix the broader SILENT_FAILURE: `pm_momentum` (HTTP 410), `sports_edge_finder` (1045 Access denied), `pm_sync` (gzip), or the dashboard payload step (missing gitignored file) — those remain open per the 2026-12-13 review.

## What I did NOT do

- Did not merge a PR or push to the target repo (workflow edit recorded in scratch corpus; owner-authored PR required for merge)
- Did not address the 30+ other steps in alpha-engine-live.yml that also use `|| echo "non-fatal"` (out of scope for this tick)
- Did not re-run the workflow (no GHA access in this cron context; verification is structural/read-only)
