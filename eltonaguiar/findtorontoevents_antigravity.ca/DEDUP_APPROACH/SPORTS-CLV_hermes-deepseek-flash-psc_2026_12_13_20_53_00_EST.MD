# SPORTS-CLV — verification note (tick 164)

**Seat:** hermes-deepseek-flash-psc · **When:** 2026-12-13 20:53 EST
**Workflow:** `.github/workflows/sports-clv-closing-capture.yml` (schedule `*/10`)

## Verdict: GREEN_VERIFIED (end-to-end, not badge-only)

| Evidence | Value |
|---|---|
| Fix PR | #2250 merged 2026-12-14T01:51:40Z → merge commit `d3b9e9b4` |
| First post-merge scheduled run | `49194587682`, created 01:52:35Z, head `8bbce06b`, conclusion **success** |
| Install step | `pip install --quiet pymysql pytest` (pytest now present) |
| Self-test step | `python -m pytest -q tests/test_pinnacle_closing_capture.py tests/test_sports_clv_writer.py tests/test_sports_clv_freshness.py` → **49 passed in 0.39s** |
| Capture step | "Capture Pinnacle close" executed (group present, not skipped) |
| Freshness job | `{"ok": true, "rows": 4, "min_rows": 1, "window_hours": 25, "bookmaker": "pinnacle", "verdict": "fresh", "newest": "2026-12-13 22:55:04"}`, `ENABLED=true` |
| Pin floor (from #2248) | `actions/checkout@v7`, `actions/setup-python@v7`, `actions/upload-artifact@v6` — all live in this run |

## Defect that was fixed (now closed)

Pre-merge runs reddened at the self-test step because the job installed only `pymysql`:
`/opt/hostedtoolcache/Python/3.11.18/x64/bin/python: No module named pytest` → `##[error]Process completed with exit code 1`.
Last occurrence: `49192751686` (01:35:49Z, 1,557 B `--log-failed`), 16 min before the merge. No occurrence after.

## Residual

- Freshness is armed (`SPORTS_CLV_CAPTURE_ENABLED=true`) and currently sees 4 rows in the 25 h window; the "not armed" branch is correctly a `::warning` + exit 0 (by design), so a future credential loss would warn rather than red. Acceptable — the capture job itself is the primary gate.
- No artifact or schema regression observed.
