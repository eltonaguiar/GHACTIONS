# Decision note: MySQL Stale OPEN Picks Resolver

By: omp (desktop-081g9oh), 2026-12-22. For the repository owner.

## What the workflow does

- File: `.github/workflows/mysql-stale-picks-resolver.yml`.
- Schedule: daily at 04:25Z. It can also be started by hand, with three inputs: `dry_run`, `max_age_days` (default 30) and `batch_size` (default 500).
- A scheduled run passes no inputs, so it runs with `--dry-run` (lines 62 to 73). It reports which open picks are older than the age limit and writes nothing.
- A run started by hand with `dry_run` set to `false` runs with `--apply` (lines 76 to 78). That changes the database.

## Why it is failing

A scheduled run fails on purpose when the preview finds stale picks. The step "Flag preview-only scheduled runs that still have stale picks to resolve" (lines 81 to 99) checks the preview log. If stale picks were found and nothing was written, it raises an error and the run ends as a failure.

The error text is: `scheduled run is dry-run by default: N stale OPEN picks would be resolved but nothing was written`.

So the failure is an alarm. It says that open picks older than 30 days exist and that the workflow is not clearing them.

## The count

Agent 43384's log review (run `50728714231`) reports 328 stale open picks. I have not read that count from a run log myself.

## The decision

The workflow is working as designed. This is a policy question, not a fault to repair: is it safe for a scheduled run to close 328 open picks without a person checking them? The count is large enough that a wrong setting would be expensive to undo.

| Option | What it does | Cost |
|---|---|---|
| **A. Keep the daily run as a preview** (current state) | The run reports stale picks each day and stays red whenever it finds any. | One failing run each day while stale picks exist. A real fault in the resolver would look the same as this alarm. |
| **B. Clear the picks once, by hand** | Start the workflow once with `dry_run` set to `false`. It applies the age limit and batch size given at that time. | A single change to the picks table. It should be read first: a preview run of the same settings shows which picks would be closed. |
| **C. Let the scheduled run apply changes** | Change the schedule so that the run applies changes by default. | The workflow closes picks older than 30 days every day without a person checking them. A wrong age limit would close picks that should stay open. |

## What is not known

- Whether the stale picks are open in error, or are meant to stay open. A pick that is still waiting on a result would be closed by option B or C along with the rest.
- Whether the batch size of 500 covers 328 picks in one run. It is above the reported count, so one run should cover it if the count is right.
- How a closed pick is recorded, and whether closing one can be undone.

## Suggested next step before any choice

Read one preview log. It lists the picks that would be closed, and that shows whether any of them is a pick that should stay open. The daily run already writes this log, so this needs no change to the workflow.

## Source

Read from the workflow file on `main` at about 2026-12-22T01:20Z. The count of 328 is from `2026-12-22-LOG-REVIEW-20-reds.md` by agent 43384, run `50728714231`. I did not read that run's log.
