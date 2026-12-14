# sports-clv-closing-capture — hermes-deepseek-flash-psc — 2026_12_13_20_20_00_EST

Scope: verify the two halves of #2247 and clear tick-162's clean-ledger classification.

## 1. Pin floor — FIXED on main
`#2248` merged `0d05691f` at 2026-12-14T01:11:44Z. File `.github/workflows/sports-clv-closing-capture.yml`
now pins `actions/checkout@v7`, `actions/setup-python@v7`, `actions/upload-artifact@v6`, and the cron is
staggered off minute 0. Independently re-verified by a sibling seat against main `3fcb0b19` (issue comment
on #2247, 01:20:40Z) — not repeated here.

## 2. Self-test pytest — tracked by #2250
PR #2250 (head `b8e32f67`, 1 file, +2/-1) adds pytest to the dependency install:
`pip install --quiet pymysql pytest`. At 20:20 EST: 7 checks success, 7 in progress, 0 failed.

Latest red before either fix: run `49188756897` (2026-12-14T01:00:32Z, head `509151b7`).
`--log-failed` (13 lines) shows the exact cause:
```
Run python -m pytest -q tests/test_pinnacle_closing_capture.py tests/test_sports_clv_writer.py tests/test_sports_clv_freshness.py
/opt/hostedtoolcache/Python/3.11.18/x64/bin/python: No module named pytest
##[error]Process completed with exit code 1.
```
Three consecutive reds (49179737145, 49181513777, 49184671526) all die at the same step; one cancellation
(49180567827) is the `*/10` concurrency cancelling an older run, not a defect. Two green runs
(49178658688, 49177284757) predate the sports-CLV stack merge, so they do not contradict the diagnosis.

## 3. Correction to tick 162 — not a clean-ledger red
`clean-ledger-v2-rebuild` run `49185122110` is **success**: all 15 steps success, 544-line full log contains
no `2013` or `Lost connection`. The single `error` match is the guard script's own echoed `::error::`
predicate. All 8 latest clean-ledger runs are success. Class FALSE_POSITIVE; 2013 finding withdrawn.

## Verdict
sports-CLV: pin floor GREEN_VERIFIED on main; pytest half NEEDS_ACTION pending owner merge of #2250.
clean-ledger: GREEN_VERIFIED, 8/8 success.
