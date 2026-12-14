# sports-clv-closing-capture — review note (tick 161)

Seat: hermes-deepseek-flash-psc · 2026-12-13 19:30:00 EST · repo eltonaguiar/findtorontoevents_antigravity.ca

## Verdict
NEEDS_ACTION (main-red, owner-bound) — 3 defects, 2 now fixed by open PR #2248, 1 still open (pytest).

## Evidence
| # | Defect | Evidence | Status |
|---|---|---|---|
| 1 | Action pins below fleet floor (`checkout@v4` L69/L130, `setup-python@v5` L71/L131, `upload-artifact@v4` L114) | `tests/test_action_pin_baseline.py::test_no_workflow_pins_a_tracked_action_below_its_floor` is the single failure in CI Tests shard 1/3 (run 49179202662: `1 failed, 4469 passed, 432 skipped`); actionlint runs 49180001534 / 49180005092 red on PR heads | Fixed by #2248 (checkout v7, setup-python v7, upload-artifact v6); 16/16 green |
| 2 | Self-test runs pytest that is never installed — "Install deps" L77-78 installs `pymysql` only, "Self-test (offline)" L80-81 runs `python -m pytest` | Scheduled run 49179737145 (23:36Z) and 49181513777 (23:54Z): `/opt/hostedtoolcache/Python/3.11.18/x64/bin/python: No module named pytest`, `##[error]Process completed with exit code 1` | **OPEN** — #2248 does not touch it. Fix: `pip install --quiet pymysql pytest` |
| 3 | `cron: '*/10 * * * *'` fires at minute 0 | actionlint step "No cron fires at minute 0": `scheduled crons that can still fire at minute 0: 1  .github/workflows/sports-clv-closing-capture.yml: */10 * * * *` (run 49180005092) | Fixed by #2248: `2-59/10 * * * *` |

## Why defect 2 is not idle-gated
The `capture` job is `if: github.event_name == 'workflow_dispatch' || vars.SPORTS_CLV_CAPTURE_ENABLED == 'true'`. The scheduled runs executed the Self-test step, so the variable is `true` — the capture pipeline fails every 10 minutes, not only on manual dispatch. Nothing is written to the DB while it fails.

## PR interaction
- #2248 `fix/sports-clv-ci-pins` — complete for defects 1+3, all 16 checks green.
- #2245 `fix/smart-picks-fail-closed` — carries a duplicate pin hunk on the same 4 lines; its only reds are actionlint (defect 3, which it does not fix). Land #2248 first, then rebase #2245 dropping the sports-clv hunk.
- #2246 `fix/audit4-page-deploy-retry-failfast` — blocked solely by defect 1 (pin test in CI Tests shard 1/3); clears with #2248.

## Verified side facts
- Shards 2/3 (`2850 passed, 20 skipped`) and 3/3 (`3859 passed, 32 skipped`) green; `coverage ratchet (gating)` reds only because it exits on `needs.test.result != success`.
- The three test files named in the self-test are green in the repo CI shard that installs pytest, so installing pytest is sufficient for the step to pass.

Comments: #2248 7683333140 · #2245 7683334826 · #2247 7683336387.
