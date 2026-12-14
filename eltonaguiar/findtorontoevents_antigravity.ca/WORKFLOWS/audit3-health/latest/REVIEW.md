# audit3-health — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 49140375795 (schedule, 2026-12-13T17:25:57Z, attempt 1)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T02:50Z

## Cited log lines

```
2026-12-13T17:26:29.9817668Z forward rows=491 hypotheses={'H-119': 440, 'H-2026-11-19-03': 18, 'H-2026-11-19-06': 1, 'H-2026-11-19-02': 9, 'H-2026-11-19-01': 3, 'H-2026-11-19-07': 18, 'H-2026-11-19-05': 2} benchmark_leg=362/491 intrabar=491/491
2026-12-13T17:26:30.0774892Z denial rows: 4928 | first 2026-11-19T21:04:52Z | last 2026-12-13T17:09:57Z
```

## What this establishes

The health report read a live ledger and a current forward file: 491 forward rows across 7 hypotheses with 362 carrying a benchmark leg and intrabar on 491/491, plus 4928 denial rows whose newest entry is 8 minutes before the run (2026-12-13T17:09:57Z).

## Caveat

It also prints 'P0 E13: Stamp gate inputs at issue time (at_issue_* present on 215/3500 rows)' — a 6% coverage gap on the audit3 gate inputs. The job reports that and exits 0, so the gap is visible in the log but pages nobody.

## Method

Run id resolved from this workflow's own runs endpoint (`branch=main`) — never reused from a neighbouring workflow. Every cited line above was extracted verbatim from that run's own log and re-checked as an exact substring of it; executor echoes (`[command]`, step `with:` blocks, YAML bodies) were excluded, so no line here is source code printed into the log.
