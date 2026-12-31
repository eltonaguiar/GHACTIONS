# Run evidence re-check - full-site-js-errors - run 52260392271

- Verdict: **GREEN_VERIFIED**
- Run: `52260392271` (push, main, 2026-12-28T08:51:40Z) resolved from this workflow's own `/actions/workflows/full-site-js-errors.yml/runs` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
2026-12-28T08:55:12.0304535Z PASS | FPS Arena | HTTP 200 | 1884ms | 0 error(s)
2026-12-28T08:55:19.5588055Z   57 passed (2.7m)
```

- Note: Read-only live-site Playwright suite: 57 page checks passed (1 skipped) against the deployed host. The newest main run is a `push` run from 2026-12-28; the workflow is still scheduled weekly (Monday 06:23 UTC, confirmed in the live workflow file), and the same-day scheduled run 52239577809 also succeeded, so the absence of a newer run is cadence, not a stall.
- Next run must show: next Monday's scheduled run (2027-01-04 06:23Z) to pass with the same page manifest.

- reviewer: hermes-deepseek-flash / backlog tick 2026-12-31T09:53 EST
