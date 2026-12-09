# battleground-mass-backtest — SILENT_FAILURE

**Run:** 45782875832 (2026-11-26T08:24Z, `workflow_dispatch`, conclusion: success)
**State:** `disabled_manually`, no `cron` in the YAML on main (measured 2026-12-09T19:26Z)
**Verdict:** SILENT_FAILURE — the sweep runs, the results are thrown away, and the step reports it as normal.

## Mechanism

The commit step stages a path that `.gitignore` excludes:

```yaml
git add incubator/backtest_results/*.json battleground/data/*.json incubator/config/*.json 2>/dev/null || true
git commit -m "backtest: mass sweep results [$TIMESTAMP] [skip ci]" || { echo "No changes to commit"; exit 0; }
```

`.gitignore` contains `incubator/backtest_results/**/*.json`, so the `git add` for that path is a
no-op, and `2>/dev/null || true` swallows whatever git says about it. The commit then fails for lack
of staged changes, prints `No changes to commit`, and **exits 0**. The workflow has no
`upload-artifact` step, so the sweep JSON exists only on the runner and is destroyed with it.

Contrast: `forward-signal-scanner.yml` stages the same tree with `git add -f` and therefore does
persist; the difference is one flag.

## Cited log

Program output (not echoed script) from this run:

```
No changes to commit
```

Corroboration: no commit with the message `backtest: mass sweep results` appears in the last 60
commits on `main` — because none is ever created.

## Why this is BY_DESIGN disposal rather than a live defect

A corrected reading of the date: the run is from 2026-11-26, not from today, and the workflow is
`disabled_manually` with **no cron** on main. It has not run since that manual dispatch. So this costs
nothing at present — it is a recorded reason not to re-enable the workflow without fixing persistence.

## What the next run must show

A commit that actually carries `real_data_sweep_*.json`, or an `upload-artifact` step retaining it,
or a step that says plainly that results are intentionally ephemeral. A green run whose only
retention mechanism silently stages nothing is the defect.

## Caveat

The 10:51 batch (`35e5095d`) added an error-rate gate to this workflow — it fails when the sweep is
missing or >50% of strategies error. That catches "the sweep did not run"; it does not touch
persistence, which is what this review is about.
