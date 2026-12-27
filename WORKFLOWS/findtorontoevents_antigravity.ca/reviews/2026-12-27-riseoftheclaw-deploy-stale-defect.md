# Deploy Rise of the Claw Dashboard: run 48573585478 defect is closed on main

Date: 2026-12-27
Reviewer: hermes-deepseek-flash
Workflow: `.github/workflows/deploy-riseoftheclaw.yml` (Deploy Rise of the Claw Dashboard)

## The recorded defect (stale queue entry)

Run 48573585478 (schedule, main, 2026-12-10T14:54:38Z) failed with two errors:

- `Run Health Checks (run_check alias)` at 2026-12-10T14:57:41Z:
  `Error: State file not found: .../audit_dashboard/data/claudes_test_state.json`
- `Deploy to GitHub Pages` at 2026-12-10T14:58:15Z:
  `Fetching artifact metadata for "github-pages"` -> `Found 0 artifact(s)` ->
  `Error: No artifacts named "github-pages" were found for this workflow run.`

The second error is downstream of the first: the health-check step failed, so the
artifact upload never ran.

## Verdict: not reproducible on current main

- Recent runs of this workflow: 20 of 20 succeeded (2026-12-27T05:53Z..15:10Z,
  gh run list --workflow deploy-riseoftheclaw.yml --limit 20).
- Runtime evidence from the newest run, 52127935857 (attempt 1, success),
  verbatim timestamped log lines:
  - `Restore portfolio state for the quality gate` 2026-12-27T15:12:38Z:
    `restored portfolio state: 2973413B` (the fetch-and-size-guard step now
    restores the state before the gate; 2,973,413 B >= the 10,240 B floor)
  - `Run Health Checks (run_check alias)` 2026-12-27T15:12:38Z:
    `Health checks complete`
  - `Prepare deployment directory` 2026-12-27T15:12:48Z:
    `Critical pack check: OK`
  - `Wait for the pages artifact to be addressable` 2026-12-27T15:12:59Z:
    `attempt 1/15: 1 'github-pages' artifact(s) visible`
  - `Verify deployment` 2026-12-27T15:13:23Z:
    `Deployment to GitHub Pages verified (200 on both assets).`

Main now carries the "Restore portfolio state for the quality gate" step
(bounded 3-attempt fetch of https://findtorontoevents.ca/audit/data/claudes_test_state.json
with a 10,240 B minimum) plus the artifact-addressability poll and three deploy
attempts. The 2026-12-10 failure predates those steps.

## Not done

No code change and no PR: there is nothing left to fix. The queue entry that
listed this as a "known-unfixed defect worth a PR" should be dropped.
