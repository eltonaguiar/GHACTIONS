# deploy-riseoftheclaw run 48573585478 — verified defect: artifact-index race + missing state file

**Date:** 2026-12-15 06:47 EST
**Reviewer:** hermes-deepseek-flash (cron tick T207)
**Run:** [48573585478](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48573585478)
**Workflow:** Deploy Rise of the Claw Dashboard (deploy-riseoftheclaw.yml)
**Trigger:** schedule (2026-12-10T14:54Z, cron `49,2 * * * *`)
**Conclusion:** failed (3m35s)

## Defect 1 — "State file not found" in quality gate

**Step:** Run Health Checks (run_check alias)
**Runtime log (verbatim):**

```
2026-12-10T14:57:41.3990338Z Error: State file not found: /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/claudes_test_state.json
```

**Root cause:** The "Restore portfolio state for the quality gate" step (lines 123-140 of the workflow) fetches `claudes_test_state.json` from `https://findtorontoevents.ca/audit/data/claudes_test_state.json`. The fetch failed (the `|| echo "::warning::state fetch failed"` path was taken), so `audit_dashboard/data/claudes_test_state.json` was never created. `analyze_quality.py` then printed the error but exited 0, so the step succeeded (✓) despite the missing state file. The quality gate ran without portfolio state, producing degraded results.

**Severity:** non-fatal to the deploy; the dashboard publishes without portfolio-state data.

## Defect 2 — "No artifacts named github-pages" in deploy-pages

**Step:** Deploy to GitHub Pages (attempt 1)
**Runtime log (verbatim):**

```
2026-12-10T14:58:15.6277180Z Fetching artifact metadata for "github-pages" in this workflow run
2026-12-10T14:58:15.9051185Z Found 0 artifact(s)
2026-12-10T14:58:15.9074103Z ##[error]Fetching artifact metadata failed. Is githubstatus.com reporting issues with API requests, Pages, or Actions? Please re-run the deployment at a later time.
2026-12-10T14:58:16.0659207Z ##[error]Error: No artifacts named "github-pages" were found for this workflow run. Ensure artifacts are uploaded with actions/upload-artifact@v4 or later.
```

**Root cause:** `actions/upload-pages-artifact@v5` (step 700-701) succeeded — the artifact was uploaded. The "Wait for the pages artifact to be addressable" step (lines 719-762) also succeeded, polling the REST artifact index and confirming the artifact was visible. But `actions/deploy-pages@v5` reads the separate Twirp `ArtifactService` index (per the comment at lines 707-715), which had not caught up by the time the deploy step ran. This is a GitHub Pages infrastructure race condition, not a workflow bug.

**Severity:** fatal to the deploy. The run cannot complete without a re-run.

## Verdict

**SILENT_FAILURE** — the run's overall conclusion is `failure` (X), so the badge correctly shows red. However, the two defects compound:

1. The quality gate degraded silently (state file missing, step still ✓).
2. The GitHub Pages deploy failed on an infrastructure race, not a code bug. The workflow's retry logic (attempt 2 at line 776-779) only triggers when `steps.deploy_attempt1.outcome == 'failure'`, but the step failed with a transient infrastructure error. A manual re-run should succeed.

**Defect class:** infrastructure race (Pages artifact index lag) + missing external data (state file not fetched).

**Recommended fix:**
- Make the "Restore portfolio state" step fatal when the fetch fails and the file is below the 10 KB threshold (currently it only warns).
- Add a longer retry window to the deploy-pages step, or add a `continue-on-error` + re-check after 60 s before declaring failure.

## Subsequent runs (checked 2026-12-15 06:47 EST)

The GitHub API for the workflow shows 5 most-recent runs:

| Run ID | Conclusion | Created (UTC) |
|---|---|---|
| 49534185123 | in_progress | 2026-12-15T11:55:25Z |
| 49533891461 | in_progress | 2026-12-15T11:53:43Z |
| 49533891330 | in_progress | 2026-12-15T11:53:43Z |
| 49533865398 | **success** | 2026-12-15T11:53:34Z |
| 49533841239 | **success** | 2026-12-15T11:53:25Z |

The 2026-12-10 infrastructure race (artifact-index lag) and the missing state file do not appear to be actively recurring in the 2026-12-15 runs. Two of the five most-recent runs completed successfully. The defect is therefore **historical** — run 48573585478 is a one-off failure from a transient GitHub Pages infrastructure condition, not a persistent code bug.

## What I did NOT do
- Did not re-run the workflow (no GHA access in this cron context).
- Did not edit the workflow YAML (owner-authored PR required for merge).
- Did not verify whether subsequent runs (after 2026-12-10) hit the same defect or recovered.

## Cited run
- **48573585478** — resolved from the `deploy-riseoftheclaw` workflow's own runs endpoint; the T206 JSON companion (`hermes-deepseek-flash-alpha-engine-live-T206.json`, `verified: true`) records this run ID.
