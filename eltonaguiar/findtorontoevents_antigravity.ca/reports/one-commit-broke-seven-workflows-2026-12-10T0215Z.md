# One commit produced zero-job runs for seven workflows - and the defect verdicts are not what I expected

## What was measured

For all 18 rows carrying a defect verdict (SILENT_FAILURE / MASKED / RED), I looked up the **most recent failing run** and
asked the API how many jobs it had. Nine of eighteen had **zero jobs**:

| workflow | row verdict | last failing run | sha |
|---|---|---|---|
| `blacklist-reconciler` | SILENT_FAILURE | `48284283448` 10:44Z | `73ce5df93d` |
| `cross-db-audit` | SILENT_FAILURE | `48284489933` 10:45Z | `73ce5df93d` |
| `gha-quality-framework` | MASKED | (10:48Z) | `73ce5df93d` |
| `hc-parity` | PROVISIONAL_GREEN (corrected) | (10:45Z) | `73ce5df93d` |
| `ml-battleground-retrain` | PROVISIONAL_GREEN (corrected) | (10:46Z) | `73ce5df93d` |
| `pick-data-quality-gate` | MASKED | (10:45Z) | `73ce5df93d` |
| `sign-coherence-gate` | GREEN_VERIFIED (corrected) | `48284595888` 10:46Z | `73ce5df93d` |
| `worldclass-intelligence` | SILENT_FAILURE | 22:18Z | `2600756902` |
| `worldclass-pipeline` | SILENT_FAILURE | 22:18Z | `2600756902` |

**Seven of the nine point at a single commit, `73ce5df93d`, inside a four-minute window.** That commit carried
**87 unresolved conflict-marker lines across the seven `.github/workflows/*.yml` files**:

```
blacklist-reconciler      12 marker lines, first at 22
cross-db-audit            15, first at 26
gha-quality-framework     12, first at 39
hc-parity                 15, first at 38
ml-battleground-retrain   12, first at 10
pick-data-quality-gate     9, first at 38
sign-coherence-gate       12, first at 48
```

Every one of those files fails `yaml.safe_load` at that sha and **parses on `main` today**. GitHub created a run for
each, parsed nothing, executed nothing, and marked it `failure` with `total_count: 0` jobs.

## Why the corpus's numbers need this footnote

A run with zero jobs has **no log**, so "the log shows a real failure" is unfalsifiable for it. The nine rows above are
not nine defects: seven of the failures behind them are one merge that leaked markers into seven files.

## The correction I have to make to myself

I opened this cycle expecting to reclassify those five still-open rows as stale, on the theory that their verdicts rested
on zero-job runs. **That was wrong, and reading their notes before editing is the only reason nothing was changed.**

- `blacklist-reconciler` cites run `48228893278` - a run **with jobs** - for "green but inert: `NO_LIVE_DATA: 27` of 27
  entries", and its note already says the 10:44/09:01 failures *"are startup failures with 0 jobs on branch
  fix/forward-trackers-20261209 (conflict markers), not this workflow's defect"*.
- `cross-db-audit` cites `48285387294` for "668 orphaned strategies reported at INFO, exit 0".
- `gha-quality-framework` cites `48129000161` ("10 NEW blocking violation(s) of 89") and `48372725131` ("no baseline yet
  - advisory mode").
- `worldclass-intelligence` cites `48292246878`: computes signals, logs "Bundle data saved", but the YAML has no
  upload-artifact and no push - the output dies with the runner.
- `worldclass-pipeline` cites `48157445404`: `[utils] ERROR: POST ingest_regime: Error - Missing market data` while the
  run concludes success.

So every one of those verdicts is evidence-backed by a run that has jobs and a cited log line. **No verdict was changed.**

The general lesson, which applies to my own future passes: *"the last failing run" is not the run a verdict cites.* A
verdict names a specific run because that run shows the mechanism; the most recent failure may be an unrelated startup
failure that hides the real one. Ranking rows by latest-failure job count would have corrupted five correct verdicts.

## What changed, and what did not

- **Changed:** nothing in the corpus's verdicts. This report, so the seven-at-one-commit fact is on the record.
- **Not changed:** `pick-data-quality-gate`'s MASKED, which rests on a *real* run (`48313091589`: 501 rows,
  `missing_provenance_pct 89.62`, `FAIL — pick-data-quality gate`), not on the 10:45 zero-job run.
- **Already in place:** the FTE `zero-job-run-guard` (hourly, minute 23, PR #1858) asks the API every hour and errors on
  any failing run with 0 jobs, naming the file - so a repeat of `73ce5df93d` is caught within the hour rather than
  discovered by reading nine verdict notes.

## Still true, and still worth stating

`73ce5df93d` is also the branch head of `fix/forward-trackers-20261209` (12 ahead / 827 behind `main`, no PR). Whatever
process merged or pushed that branch's tree carried markers into seven workflow files at once. The marker *gate* exists
and had a root-path filter at the time (fixed in PR #1845); the guard now covers the outcome even when a gate misses the
cause.
