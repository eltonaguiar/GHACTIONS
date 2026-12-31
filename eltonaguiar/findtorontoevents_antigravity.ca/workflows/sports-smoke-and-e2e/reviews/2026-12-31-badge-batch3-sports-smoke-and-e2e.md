# Badge batch 3 - sports-smoke-and-e2e - 2026-12-31

- **Verdict:** GREEN_VERIFIED (confirmed, but stale)
- **Run:** 43774227781 (newest on main; conclusion success, schedule, created 2026-11-15T23:20:00Z, head 55361e67)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow sports-smoke-and-e2e.yml --branch main`; log read with `gh run view 43774227781 --log`; lines asserted verbatim.

## Cited runtime evidence (verbatim)

```log
Running 5 tests using 1 worker
✓  5 [Desktop Chrome] › tests/sports_betting_js_errors.spec.js:125:3 › sports-betting.html JS errors + tabs › all tabs switch without throwing (6.8s)
5 passed (20.6s)
```

## Mechanism

Playwright smoke over sports-betting.html: 5/5 passed. The verdict is honest for this run but stale - there has been no main-branch run since 2026-11-15 (46 days), so it says nothing about today's page.

## Next run must show

A run after 2026-11-15 with the same 5-test pass, or a schedule/skip decision if the workflow is intentionally dormant.
