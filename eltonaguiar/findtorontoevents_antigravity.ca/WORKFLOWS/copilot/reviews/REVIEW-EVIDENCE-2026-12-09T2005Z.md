# copilot — BY_DESIGN (GitHub-managed, no file to review)

**State:** active in Actions; **no YAML exists in the repository** — this workflow is created and owned by
the platform (Copilot coding agent), like Dependabot's two updaters and Pages' deployment job.

## Why there is no corpus review document until now

The corpus review rubric requires a cited log line from a workflow file the corpus stores. There is no file
to store and no `WORKFLOWS/<slug>/latest/workflow.yml` to extract, so the row could never satisfy the
rubric. That gap is recorded here rather than left as a silent zero.

## What can be said from evidence

The workflow appears in `/actions/workflows` with a platform path (`dynamic/copilot/…`), which is how the
GitHub-managed set is identified in `tools/check_dark_workflows.py`: those four entries are counted as
`dynamic` and excluded from the dark-workflow gate for exactly this reason.

## Disposition

BY_DESIGN. Not a defect, not runnable code this repository owns, and nothing to fix. If the platform ever
publishes a definition, this row becomes reviewable and the verdict should be revisited.
