# 89.62% of closed picks have no provenance, and the gate that says so cannot fail

**Verified 2026-12-09T22:35Z** from run **48313091589** (2026-12-09T13:30:42Z, `schedule`, conclusion **success**) -
`pick-data-quality-gate`, the daily gate over the canonical closed-picks ledger.

## What the run printed

```
{
  "n_total": 501,
  "passed": false,
  "checks": [
    { "name": "mislabels",               "value": 0,     "cap": 0,    "pass": true  },
    { "name": "missing_provenance_pct",  "value": 89.62, "cap": 30.0, "pass": false },
    { "name": "toxic_pct",               "value": 0.0,   "cap": 40.0, "pass": true  },
    { "name": "never_closed_pct",        "value": 0.2,   "cap": 5.0,  "pass": true  }
  ],
  "signal_ts_coverage_after_backfill_pct": 12.4,
  "source_coverage_after_backfill_pct": 79.8,
  "duplicate_groups": 0,
  "toxic_rows": 0,
  "_mutated_ledger": false
}
FAIL - pick-data-quality gate (501 rows)
```

**and the job concluded success.**

## The two numbers that matter

1. **`missing_provenance_pct` 89.62 against a 30% cap** - nearly nine in ten closed picks cannot be traced to the
   source that produced them. That is 3x the cap, and it is not marginal.
2. **`signal_ts_coverage_after_backfill_pct` 12.4** - this is the more damaging one. Even *after* the backfill step,
   only **12.4%** of rows carry a signal timestamp. A pick with no signal time cannot be aligned to a bar, so its
   entry cannot be checked against the market it claims to have called.

`source_coverage_after_backfill_pct` is 79.8, so the backfill is recovering *some* source attribution but almost no
timestamps. **A backfill that leaves 87.6% of rows without a timestamp is not doing the job its name promises**, and
that is very likely the upstream cause of the provenance figure rather than a separate defect.

This also explains something I saw directly in the payload: rows in `picks.recent_closed` carry `source: null` and
`system: null` while `source_system` is populated for others. Per-source expectancy (the table I published an hour ago)
is computed over the subset that *does* have attribution - which is now a known, measured minority.

## Why a failing gate is green

The workflow documents its own arrangement, in its header:

```
# REPORT-ONLY by default: the job stays green while the summary + an ::error annotation carry the
# verdict. Set repo variable PICK_QUALITY_ENFORCE=1 to make rc!=0 fail the job.
# Historical note: until 2026-12-09 the pipe swallowed the exit code and the final step could not fail.
```

The step also carries `continue-on-error: true`. So there are **two independent reasons** a failing data-quality check
cannot fail the build: the variable is unset, and the step tolerates failure.

This is the corpus's own `SILENT_FAILURE` definition - *green job, failed step masked* - with the mask applied
deliberately and documented. Being deliberate does not make it a gate; it makes it a report. And the report has been
saying `"passed": false` on a daily cron.

## The one-line action, and why I am not taking it

Setting `PICK_QUALITY_ENFORCE=1` turns this into a real gate. It would also make CI **red every day until provenance is
fixed**, on a repository where a red `ci-tests` already trains people to ignore the board. That is a judgement for the
owner, not for me - flipping it unilaterally would be the same "make it noisy so it gets ignored" mistake in the other
direction.

**Recommended sequence:**

1. Fix `tools/backfill_provenance.py` so `signal_ts_coverage_after_backfill_pct` moves - that is the actual defect.
2. Re-run the gate; provenance should fall below 30% as a consequence.
3. Then set `PICK_QUALITY_ENFORCE=1`, so the gate locks in the fixed state instead of failing from day one.

Until step 3, the honest description of this workflow is "a daily report that has been saying FAIL for at least today"
- not a gate. Its corpus verdict stays **MASKED**, which is the right word for it.
