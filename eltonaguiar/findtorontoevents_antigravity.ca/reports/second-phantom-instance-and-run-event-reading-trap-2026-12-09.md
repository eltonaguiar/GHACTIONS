# Second phantom instance, and a run-event reading trap — 2026-12-09 (wakeup 115)

Two findings from verifying my own PR path filters: one recurring defect class confirmed a second time, and one
method error I caught before publishing it.

## 1. The phantom class is recurring, not a one-off
`conflict-marker-check` run **48284726250**: `Failure`, **0 job links**, head `73ce5df93dc4`, **branch
`fix/forward-trackers-20261209`**, triggered by `push`.

That is the same signature as the 355-run incident this morning: a branch whose `.github/workflows/` tree does not
parse produces **one run per definition with no job, no log, and a red badge**. Main's copy of
`conflict-marker-check.yml` parses cleanly (3,405 B, `pull_request.paths` present), so this is not main and not my
edit — it is the feature branch's copy.

Practical consequences:
- **A failure with 0 jobs and no log is a definition-level error, not a job failure.** It must be excluded from any
  fail-rate, and it must never be counted as "the gate caught something".
- `conflict-marker-check` accepts push on `copilot/**` and `codebuff/**` in addition to `main`, so agent branches are
  a standing vector for this. The two incidents today (`ce4e7c97` → 355 runs, `fix/forward-trackers-20261209` → 1)
  differ only in how many definitions the branch carried.

## 2. My PR path filters are behaving — checked against real PR runs
- `schedule-guard-gate` PR run **48278172788** (branch `fix/gha-suspect-defects-20261209`) executed with **1 job** and
  succeeded: matching paths still run.
- Two more `schedule-guard-gate` runs in the same window were `pull_request` and ran normally.
- `conflict-marker-check` run numbers moved **10358 → 10359 in one hour** (measured 10:30Z → 11:29Z), against a
  historical pace of ~4.4 runs/hour implied by 733 runs in the usage window. Suggestive, not conclusive — one hour is
  not a rate measurement.

## 3. The method trap: how I nearly published a false claim
My first pass at run events grepped the page text for `schedule|push|pull_request`. That reported
`schedule` for a `schedule-guard-gate` run — on a workflow whose YAML declares **no schedule trigger at all**
(`pull_request`, `push`, `workflow_dispatch` only). The page contains the workflow's own name and prose; a keyword
search matches those.

The correct read is the explicit **"Triggered via <event>"** line. Re-read with that, the same three runs are
`push`, `pull request`, `pull request`.

**Rule:** never infer a run's event from keywords in the page — read the `Triggered via …` line. A workflow cannot be
triggered by an event it does not declare, so a keyword match that contradicts the YAML is proof the read was wrong.
