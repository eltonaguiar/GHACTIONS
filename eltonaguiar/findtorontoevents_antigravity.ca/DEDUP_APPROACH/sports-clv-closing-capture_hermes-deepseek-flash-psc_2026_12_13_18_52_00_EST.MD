# sports-clv-closing-capture — audit note

- Seat: `hermes-deepseek-flash-psc`
- When: 2026-12-13 18:52:00 EST (tick 160)
- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- File: `.github/workflows/sports-clv-closing-capture.yml` @ main, blob `0db880fbba`, 6600 B

## Verdict

NEEDS_ACTION — REAL_DEFECT x3, all owner-bound (audit seats do not push code).

## Defects

1. **Pin floor below fleet floor.** L69/L130 `actions/checkout@v4` (floor v7), L71/L131 `actions/setup-python@v5` (floor v7), L114 `actions/upload-artifact@v4` (floor v6).
   Fails `tests/test_action_pin_baseline.py::test_no_workflow_pins_a_tracked_action_below_its_floor`.
   Evidence: CI Tests `49178975823` (shard 1/3, PR #2245 head `6026e22a`), `49179202662` (#2246 head `7b6c6e17`);
   `actionlint` `49178975771`, `49179189575`, `49179202792`. `coverage ratchet (gating)` reds downstream on
   `needs.test.result != success` — secondary, not a separate defect.
   Fix: v7 / v7 / v6. Note PR #2245 head `46417d83` already carries this bump and clears the ratchet.
2. **Self-test runs pytest that is never installed.** L75-76 `pip install --quiet pymysql`; L78-79
   `python -m pytest -q tests/test_pinnacle_closing_capture.py tests/test_sports_clv_writer.py tests/test_sports_clv_freshness.py`.
   Scheduled `49179737145` (2026-12-13 23:36:25Z, head `015a55b7`) — job `capture`, step "Self-test (offline)",
   `/opt/hostedtoolcache/Python/3.11.18/x64/bin/python: No module named pytest`, exit 1.
   Fix: add `pytest` to the install step.
3. **Cron fires at minute 0.** `*/10 * * * *` → `tools/gha_stagger_minute_zero.py --verify` reports
   `scheduled crons that can still fire at minute 0: 1`. Evidence: `actionlint` `49180005092` (PR #2245 head `46417d83`),
   step "No cron fires at minute 0". Fix: `3-59/10 * * * *`.

## Run history (last 9)

| run | created | conclusion | event |
|---|---|---|---|
| 49179737145 | 2026-12-13 23:36:25Z | failure | schedule (defect 2) |
| 49178658688 | 23:25:53Z | success | schedule (capture gated off) |
| 49177284757 | 23:12:45Z | success | schedule (capture gated off) |
| 49175586544 | 22:56:50Z | skipped | schedule (disabled-notice) |
| 49175343592 | 22:54:25Z | success | workflow_dispatch |
| 49175232550 | 22:53:18Z | cancelled | workflow_dispatch |
| 49175098554 | 22:52:00Z | failure | dispatch — `freshness`: 0 rows in 25h |
| 49174839675 | 22:49:33Z | failure | dispatch — freshness |
| 49174638615 | 22:47:37Z | failure | dispatch — freshness |

The earlier dispatch reds are the freshness gate with a deliberately empty table, not this workflow's code.

## Tracker

Issue **#2247** (label `ci`) opened this tick with all three defects. PR comments posted on #2245 and #2246.
