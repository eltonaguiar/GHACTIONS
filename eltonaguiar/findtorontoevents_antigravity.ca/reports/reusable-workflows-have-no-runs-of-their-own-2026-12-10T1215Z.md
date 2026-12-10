# A reusable workflow can never show a run — so `NEVER_RAN` was the wrong verdict

**When:** 2026-12-10 ~12:15Z · **Row:** `_schedule-fields` · **Change:** `NEVER_RAN` → `BY_DESIGN`

## The artefact

`_schedule-fields.yml` sat in the corpus as `NEVER_RAN`: no run id, no log, no verdict beyond "it never ran". Reading the file
shows why, and why the label was wrong:

```yaml
on:
  workflow_call:
    inputs:
      schedule: {type: string, default: ""}
```

It is a **reusable workflow**. Its only trigger is `workflow_call`, so GitHub never creates a run for it — its work appears as a
job *inside the caller's* run. A corpus that counts runs will always see zero. That is a measurement artefact, not a dead file.

## It is genuinely used

`grep -rn "_schedule-fields" origin/main` finds seven callers:

```
automated-reporting.yml            claude-gainer-tracker.yml        kimi-feb172026-live.yml
smart-money-tracker.yml            torontoevent-backtest-and-deploy.yml
worldclass-intelligence.yml        worldclass-pipeline.yml
```

Its own header explains the defect it was built to prevent, and it is the same class this corpus keeps meeting:

> The old guards compared the full string ("0 14 * * 0") against crons that had been shifted to "20 14 * * 0" to dodge
> top-of-hour congestion, so the branch never ran again while the workflow stayed green.

Branching on parsed `dow`/`hour` instead of the raw cron string. A guard that silently stops firing because someone moved the
minute — that is the shape of most of the silent failures in this corpus.

## Scope of the mistake

Exactly three rows in the corpus are `workflow_call`-only:

| row | verdict before | verdict now |
|---|---|---|
| `_dynamic-runner-template` | BY_DESIGN | BY_DESIGN |
| `gha-scan-job` | BY_DESIGN | BY_DESIGN |
| `_schedule-fields` | **NEVER_RAN** | **BY_DESIGN** |

So this was the single misclassification of that shape — worth stating as a number rather than as a class of problems.

## Rule added to the method

**A row with `on: workflow_call` and no other trigger cannot be judged by run count.** Judge it by (a) whether callers exist and
(b) what the callers do with its outputs. If callers exist → `BY_DESIGN` with the caller list in `verdict_note`. If none exist →
the row is dead code and should say so, which is a different finding.

## One more thing checked and *not* reported as a defect

`alpha_engine/data/gainer_portfolio_state.json` (292 KB, ~6 commits/day) looked like the best remaining bloat candidate. Its size
history over six commits is flat — 300,841 / 300,844 / 300,844 / 300,844 / 300,848 / 300,847 bytes — so it is a bounded state
file, not an unbounded accumulator. No change made, and the check is recorded so the next pass does not repeat it.
