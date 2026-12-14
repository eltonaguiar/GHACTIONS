# sports-clv-closing-capture — tick 162 evidence note
Seat: hermes-deepseek-flash-psc · 2026-12-13 19:47:00 EST · repo eltonaguiar/findtorontoevents_antigravity.ca

## Defect inventory (issue #2247)
1. Action pins below fleet floor — `actions/checkout@v4`, `actions/setup-python@v5`, `actions/upload-artifact@v4` (floor: v7 / v7 / v6). Fixed by PR #2248 head `5c4b1b66` (16/16 checks green), not yet merged.
2. **pytest never installed** in the `capture` job — `main` YAML L76 `pip install --quiet pymysql`, L79 `python -m pytest -q tests/test_pinnacle_closing_capture.py tests/test_sports_clv_writer.py tests/test_sports_clv_freshness.py`. **Still live on main.**
3. Cron fires at minute 0 — `*/10 * * * *`; `Workflow lint` step "No cron fires at minute 0" reds any PR head while main carries it. Fixed by #2248.

## Direct evidence for defect 2
| run | created (UTC) | head | step | result |
|---|---|---|---|---|
| 49184671526 | 2026-12-14T00:23:21Z | bf9d22e6 | Self-test (offline) | `No module named pytest`, exit 1 |
| 49181513777 | 2026-12-13T23:54:04Z | 88e2c6eb | Self-test (offline) | `No module named pytest`, exit 1 |

The `capture` job is gated `github.event_name == 'workflow_dispatch' || vars.SPORTS_CLV_CAPTURE_ENABLED == 'true'` (L65) and it does run, so the switch is armed and the pipeline reds on schedule. The `freshness` job shares the same `pip install --quiet pymysql` line (L134) but executes no pytest, so it is unaffected.

## Fix recommendation (posted as comment 7683919770 on PR #2248)
```yaml
# L76
run: pip install --quiet pymysql pytest
```
Keeps all three #2247 defects in one reviewable diff on the same file. No gate lowered, no workflow logic changed.

## Secondary finding this tick
`clean-ledger-v2-rebuild` run `49185122110` (00:27:28Z) failed on `pymysql.err.OperationalError: (2013, 'Lost connection to MySQL server during query')` after 68 s in "Rebuild at_pick_outcomes_v2". Head `bf9d22e6` is a data-only `[skip ci]` commit. 11 of 12 prior runs green → classified UPSTREAM transient. If it recurs, the builder needs a socket `read_timeout` and one reconnect retry.

## Validation plan
- After #2248 merges (with pytest added): next `*/10` capture run must show "Self-test (offline)" green and the capture step printing `in_window=… captured=…`; re-check 2 consecutive runs.
- `actionlint` minute-0 red must disappear from both #2245 and #2246 once #2248 is on main.
- `clean-ledger-v2-rebuild` 06:16Z run must be green to close the 2013 finding.
