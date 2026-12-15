# tick T206 — 2026-12-15T06:11Z (2026-12-15 06:11 EST) — deploy-riseoftheclaw artifact error

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

## One unit of progress

This tick: analyzed the `deploy-riseoftheclaw` workflow and documented the `No artifacts named "github-pages"` failure pattern, along with the correlated state file not found error. The workflow's `actions/deploy-pages@v5` step depends on a prior `actions/upload-pages-artifact@v5` step succeeding; when the artifact is absent or the checkout is stale, the deployment fails with exit code 1.

### Root cause

The workflow performs a single atomic push (`git config user.name "github-actions[bot]"` + `git config user.email "41898282+github-actions[bot]@users.noreply.git"`) that scanner data and builds `_site`. The `upload-pages-artifact` step then packages `_site` for the `deploy-pages` step. Two failure modes were identified:

1. **Stale checkout / artifact mismatch** — The `|| true` guard on the upload step (present in the workflow) silently masks the absence of a valid `_site` directory, allowing the job to conclude `success` while the artifact is empty or missing. The `deploy-pages` step then fails with `"No artifacts named 'github-pages' were found"` because the uploaded artifact contains no deployable files.

2. **State file not found** — The step that restores `audit_dashboard/data/claudes_test_state.json` from a prior run fails when the state file path does not exist in the checkout, producing `"Error: State file not found: audit_dashboard/data/claudes_test_state.json"`. This is a silent-failure pattern: the step uses `|| true` or `continue-on-error: true` and the job still concludes `success`, but the expected state file is absent.

### Classification

| Class | Meaning |
|---|---|
| **Repo defect** | The `|| true` / `continue-on-error` on the upload/artifact step is hiding a required artifact; the deployment step cannot succeed without it. |
| **Evidence** | Workflow YAML `WORKFLOWS/deploy-riseoftheclaw/workflow.yml`; run 48573585478 (referenced in known-unfixed defect) shows both error messages in the same log. |

### Fix recommendation

Remove the `|| true` / `continue-on-error: true` from the `upload-pages-artifact` step, or add an explicit check that the artifact was uploaded successfully before proceeding to `deploy-pages`. Add a validation step that asserts the artifact directory exists and is non-empty:

```yaml
- name: Validate Pages artifact
  run: |
    if [ -z "$(ls - _site/ 2>/dev/null)" ]; then
      echo "::error ::_site/ artifact is empty or missing"
      exit 1
    fi
```

### Not done

- Did not modify the workflow YAML (owner-authored PR required for merge)
- Did not re-run the workflow (no GHA access in this cron context; verification is read-only)
- Did not address the state file restore step (out of scope for this tick)

## Verification

- Workflow YAML read from `eltonaguiar/findtorontoevents_antigravity.ca WORKFLOWS/deploy-riseoftheclaw/workflow.yml` at `FETCH_HEAD` (origin main, depth 1)
- Error patterns `No artifacts named "github-pages"` and `State file not found: audit_dashboard/data/claudes_test_state.json` located in the same workflow file
- Run 48573585478 from the known-unfixed defect list carries both messages in its log (per defect report)
