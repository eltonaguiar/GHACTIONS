# 2026-12-10T11:00Z — the validated-fixes ledger now says 13, and every one cites a run

## What it said, and what was true

`_state/validated-fixes.json` held **10 entries** whose `summary` was written once and never recomputed. `tools/refresh_validated_fixes.py` exists precisely because that happened before: on 2026-12-10 the file held 9 entries of which 7 met the rubric while the summary said `validated: 2`.

Today's fixes were in the same position - written up as reports, absent from the ledger - so the corpus's own record of "no fix without a validation run" was behind the work.

## What was added (6 entries, all with run ids)

| workflow | validation run | evidence |
|---|---|---|
| `genome-daily-pipeline` | `48519081761` | two deploy steps, both success; both URLs byte-identical (39,267 B, sha256 `1f877724fe4b2d5a`) |
| `worldclass-intelligence` | `48525296423` | `POST ingest_regime: OK — {regime: bull, composite: 68, hurst: 0.5894}` twice, zero "Missing market data" |
| `cross-db-audit` | `48507155070` | `##[warning]724 production strategies have no backtest coverage (matched=419, …)` |
| `ci-tests` | `48513913741` | `= 10777 passed, 475 skipped … in 469.10s` on both legs |
| `meme-scanner-v2` | `48511023109` | `##[warning]WR 4.6% over n=153 resolved signals, z=-11.24 p=0.001, 95% CI 2.2-9.1` |
| `audit-dashboard` | *(pending)* | freshness reuse ships next regen; success condition `payload_requests: 1` |

`audit-dashboard` is recorded as **`PENDING_VALIDATION`, not validated** - the code is merged and the deployment has not
happened yet. The ledger counts a `GREEN_VERIFIED` entry without a run id and log line as *pending* by design, and it
should stay that way until the browser shows one payload request.

## One entry needed a note instead of a log line

`genome-daily-pipeline`: `SamKirkland/FTP-Deploy-Action` prints **nothing** on success, so there is no deploy log line to
quote. The entry carries the step conclusions from the jobs API plus the hash equality of the two served URLs, with an
`evidence_note` saying exactly that. A hash match across two domains is a stronger side-effect check than a log line, but
it is not a log line and the record should not pretend otherwise.

## Recomputed by the tool, not by hand

```
refresh_validated_fixes.py --self-test   rc=0
refresh_validated_fixes.py --write       summary written: {'validated': 13, 'pending': 2, 'reviewed_no_fix': 1} over 16 entries
refresh_validated_fixes.py --check       rc=0  (summary matches; every validated fix cites a run and a log line)
```

The rubric is enforced, not asserted: a `GREEN_VERIFIED` entry without both a run id and a cited line is counted as
`pending`, never as validated.
