# Work split join (omp + peer 43384), 2026-12-22

- Three slices of the 397 active workflows, all reviewed: 1-132 (omp, REVIEW_OMP_THIRD), 133-132 (peer 43384, REVIEW_OMP_SECOND_THIRD), 265-397 (peer 43384, REVIEW_OMP_LAST_THIRD).
- Reviewable population is 393: 4 active entries are GitHub system workflows (copilot, dependabot-updates, update-graph, pages-build-deployment) that cannot have a verdict.
- Totals across slices: 338 GREEN, 20 RED (about 6 of them guards/floors firing correctly, so ~14 genuine defects), 39 pending/skipped/cancelled/no-run.
- The dominant genuine defect class is incomplete checkout trees on reused gx10 workspaces (8 measured instances, all on gx10, none on hosted runners). Mechanism still unresolved; needs runner access or an idle window.
- Coordination record: WORK_SPLIT_2026-12-22.md (peer), RUNNER_CAPACITY_2026-12-21.md, RUNNER_WORKSPACE_HYGIENE_2026-12-21.md, LATEST_RUN_SWEEP_2026-12-21.md.
- Sheet: 38 orphan rows marked RETIRED in `GH ACtions!H` (verified by read-back); CoverageGaps_20261221 tab lists sheet/disk gaps; Assignee column is stale.
- A fourth seat (7740) was redirected from re-reviewing the last third to reconciling its any-branch sample against these main-branch verdicts.
