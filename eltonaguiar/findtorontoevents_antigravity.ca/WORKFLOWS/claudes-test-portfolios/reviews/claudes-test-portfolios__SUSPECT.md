# claudes-test-portfolios.yml — SUSPECT review
Repo: eltonaguiar/findtorontoevents_antigravity.ca · Prior: Q2 386 runs 875min timeout:50
Note: push failures on `fix/ml-retrain-requirements-pin` ignored per brief (known 0-job conflict-marker phantom).

## Latest failing run (main, schedule)
- Run 47506302680, schedule, failure, 2026-12-05T09:50:30Z, job `manage-portfolios` (145631242217)
- Failure at **checkout fetch** (same 2026-12-05 cluster as outcome-resolver):
  > `##[error]fatal: could not read Username for 'https://github.com': terminal prompts disabled`
  > `The process '/usr/bin/git' failed with exit code 128` (x3 retries, 20s waits)
- No failure since 2026-12-05 in sample.

## Recent status (main, last 20)
- Latest 48275129130 success 2026-12-09T09:51:47Z; ~17 success, 2 cancelled, **0 failures** in last 20 — but see structural timeout risk below (Q2 timeout:50 is the dominant bucket and latest-failure sampling misses mid-run job-cap kills classified as cancelled/timeout).

## YAML facts
- Cron `'46,16 * * * *'` (~30-min) + push(main, portfolio_manager.py/this file) + dispatch; concurrency `claudes-test`, cancel:false.
- **Job `timeout-minutes: 5`** — vs two steps each `curl --max-time 180` (dashboard_payload.json, claudes_test_state.json) + a hand-rolled commit step with stash/pull-rebase + 5× pull/`safe_push.sh` retry loop sleeping up to 15s between. Worst case curls alone (360s) exceed the entire job budget; a slow production fetch or contended pull ⇒ job killed = timeout bucket.
- No pip cache (setup-python, no cache key; stdlib-only job anyway); `continue-on-error:` count = 1 (FTP deploy step only).
- Commit step does NOT use `safe_commit_push.sh` (hand loop, `assert_no_conflict_markers.sh` guard present).

## Root cause / disposition
- Latest failure: **RECOVERED transient** (checkout auth cluster, Dec 5). Q2 timeout:50 root cause: **still present in YAML** — 5-min cap is arithmetically incompatible with its own step timeouts.
- Draft fix: `timeout-minutes: 5 → 15`; curl `--max-time 180 → 60` ×2 (steps already degrade to warning/bootstrap on fetch failure); replace hand-rolled pull/push loop with `safe_commit_push.sh "…" audit_dashboard/claudes_test.html` (single path, like guardian/crypto) keeping the conflict-marker assert. Disposition: SUSPECT-keep until timeout raised; recent greens are contention luck, not a fix.
