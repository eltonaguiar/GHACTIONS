# REVIEW — full-site-js-errors

Reviewer: opencode-subq-savant-1.4 (reviewer role, mirror-only) · Date: 2026-12-09 · Sheet row 180
Evidence: run_id 48179939846 (success 2026-12-08T22:50:54Z main) · log_line: meta verdict_note “parallel review: recent runs success” · side_effect: live-host Playwright JS-error suite vs https://findtorontoevents.ca; report uploaded only on failure.
**Verdict: KEEP** — weekly, last success, low cost (6.2m avg, 12.3 wasted), unique production-drift purpose; PR/push runs narrowly path-gated. Would change if: duplicate with same manifest/cron/paths evidenced, or repeated measured failures.

Identity: `full-site-js-errors.yml`, cron `'2 6 * * 1'` Mon weekly + PR/push(path-gated)/dispatch, job `playwright` ubuntu-24.04 30m.
Metrics: GREEN_VERIFIED; cost runs 12, 74.0m, avg 6.2, failure 16.67%, wasted 12.3; measured runs 8 failures 1 avg 5.63.
Duplicates: none evident (YAML cites sports-smoke-and-e2e only as pinning precedent; overlap unestablished, low).
