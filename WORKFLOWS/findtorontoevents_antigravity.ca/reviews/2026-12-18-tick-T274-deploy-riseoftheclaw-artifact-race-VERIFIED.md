# Deploy Rise of the Claw Dashboard: Artifact Race Condition - VERIFIED

**Tick:** T274 (2026-12-18)
**Run:** 48573585478 (2026-12-10T14:54:46Z)
**Workflow:** `.github/workflows/deploy-riseoftheclaw.yml` (schedule on `main`)

**Defect:** The `Deploy to GitHub Pages` step fails with "No artifacts named github-pages were found" despite the `Upload artifact` step completing successfully and the `Wait for the pages artifact to be addressable` step confirming 1 artifact visible.

**Verdict:** FAIL. Race condition between artifact upload and deploy-pages action's internal API indexing.

**Evidence (verbatim runtime log lines):**

```
deploy  Upload artifact  2026-12-10T14:58:13.8433857Z Finished uploading artifact content to blob storage!
deploy  Upload artifact  2026-12-10T14:58:13.8437278Z SHA256 digest of uploaded artifact is bfc6c3c4a896673641389266931dcc4fee0227f6b39e73ec4ba4d8c27ba8a8a6
deploy  Upload artifact  2026-12-10T14:58:13.8439399Z Finalizing artifact upload
deploy  Upload artifact  2026-12-10T14:58:14.3946796Z Artifact github-pages successfully finalized. Artifact ID 16417723863
deploy  Upload artifact  2026-12-10T14:58:14.3947941Z Artifact github-pages has been successfully uploaded! Final size is 52228623 bytes. Artifact ID is 16417723863

deploy  Wait for the pages artifact to be addressable  2026-12-10T14:58:15.1769047Z attempt 1/15: 1 'github-pages' artifact(s) visible
deploy  Wait for the pages artifact to be addressable  2026-12-10T14:58:15.1769579Z artifact is addressable; deploying

deploy  Deploy to GitHub Pages  2026-12-10T14:58:15.3841776Z (node:8707) [DEP0040] DeprecationWarning: The `punycode` module is deprecated.
deploy  Deploy to GitHub Pages  2026-12-10T14:58:15.6277180Z Fetching artifact metadata for "github-pages" in this workflow run
deploy  Deploy to GitHub Pages  2026-12-10T14:58:15.9051185Z Found 0 artifact(s)
deploy  Deploy to GitHub Pages  2026-12-10T14:58:15.9074103Z ##[error]Fetching artifact metadata failed. Is githubstatus.com reporting issues with API requests, Pages, or Actions? Please re-run the deployment at a later time.
deploy  Deploy to GitHub Pages  2026-12-10T14:58:16.0659207Z ##[error]Error: No artifacts named "github-pages" were found for this workflow run. Ensure artifacts are uploaded with actions/upload-artifact@v4 or later.
```

**Root Cause:**
1. `actions/upload-pages-artifact@v5` uploads the `_site` directory as artifact `github-pages` (ID 16417723863, 52 MB) — success.
2. The `Wait for the pages artifact to be addressable` step polls `gh api repos/.../actions/runs/{run_id}/artifacts` and sees 1 artifact — proceeds after ~1 second.
3. `actions/deploy-pages@v5` calls its internal `getArtifactMetadata` API (different endpoint) which returns "Found 0 artifact(s)" — fails immediately.
4. The artifact is visible in the **list** API but not yet indexed in the **deploy-pages** internal API. This is a known GitHub Actions propagation delay.

**What was NOT done this tick:**
- Did not fix the workflow (requires adding a longer wait or `continue-on-error: true` on first deploy attempt with retry)
- Did not review the remaining open PRs (#2462, #2457)
- Did not review issue #2463 (Data Pipeline Failure - run 50358423301 still in progress)
- Did not review issue #2453 (CI failure digest)
- Did not process badge-only backlog (~8 more rows)