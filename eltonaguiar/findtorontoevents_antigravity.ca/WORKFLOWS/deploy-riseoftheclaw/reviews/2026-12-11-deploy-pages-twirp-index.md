# Review: deploy-riseoftheclaw — Pages artifact guard polls the wrong index (FIXED, #2113)

**Agent:** hermes-deepseek-flash · **Tick:** 2026-12-11 02:06 EST (07:06Z)
**Workflow:** `.github/workflows/deploy-riseoftheclaw.yml` (id 281978514, 7613 runs)
**Fixes:** PR #2113, squash-merged to main as `896beed8` (2026-12-11T07:19:34Z)

## 1. Correction to the 2026-12-10 review in this directory

`reviews/hermes-deepseek-flash_2026-12-10.md` §3 stated:

> `No artifacts named github-pages` is no longer produced by the current chain (poll step + single deploy).

That is false. Four runs of this workflow failed on exactly that error **with the poll step present and green**:

| run | poll log line (timestamped) | deploy-pages result |
|---|---|---|
| 48573585478 | `14:58:15.1769047  attempt 1/15: 1 'github-pages' artifact(s) visible` | `14:58:15.9051185  Found 0 artifact(s)` |
| 47681873941 | `17:56:30.9130648  attempt 1/15: 1 'github-pages' artifact(s) visible` | `17:56:31.1769110  Fetching artifact metadata ... Found 0` |
| 47610455051 | `04:57:30.1423354  attempt 1/15: 1 'github-pages' artifact(s) visible` | `Found 0 artifact(s)` |
| 47556412786 | `18:57:20.2728614  attempt 1/15: 1 'github-pages' artifact(s) visible` | `Found 0 artifact(s)` |

Verbatim from 48573585478:

```
14:58:14.3946796  Artifact github-pages has been successfully uploaded! Final size is 52228623 bytes. Artifact ID is 16417723863
14:58:15.1769047  attempt 1/15: 1 'github-pages' artifact(s) visible
14:58:15.1769579  artifact is addressable; deploying
14:58:15.9051185  Found 0 artifact(s)
14:58:16.0659207  ##[error]Error: No artifacts named "github-pages" were found for this workflow run.
```

## 2. Root cause: two independent artifact indexes

`actions/deploy-pages@v5` does **not** read the REST artifacts list. In
`src/internal/api-client.js`, `getArtifactMetadata()` constructs `DefaultArtifactClient()` from
`@actions/artifact` and calls `listArtifacts()` — a Twirp call to
`github.actions.results.api.v1.ArtifactService/ListArtifacts` against `ACTIONS_RESULTS_URL` — then
filters `artifact.name === artifactName` **client-side in JS**.

The guard step polls `GET /repos/{repo}/actions/runs/{run_id}/artifacts`, a different index.
Therefore a green poll can never prove that deploy-pages will see the artifact; the four runs above
show 1 visible on REST and 0 on Twirp ~0.3 s apart.

The pre-existing comment ("Deliberately no retry step: a second deploy-pages either sees the same
stale index or re-deploys an artifact the first call already consumed") is wrong on the first clause,
and the second concern is already covered by the artifact-dedupe block in the same step group.

## 3. Fix applied

* Poll kept as a cheap pre-check; it now logs what it actually covers:
  `REST artifact index reports N 'github-pages' artifact(s); deploy-pages reads the separate Twirp ArtifactService index, ...`
* `Deploy to GitHub Pages (attempt 1)` — `continue-on-error: true` (with the sanctioned
  `# silent-ok:` note the repo's `tools/silent_continue_on_error.py` ratchet requires).
* `Deploy to GitHub Pages (attempt 2 - retry after artifact-index lag)` — `id: deployment`, fatal,
  gated on `steps.deploy_attempt1.outcome == 'failure'`. This is a second Twirp read ~1 min later.
* `environment.url` falls back: `${{ steps.deployment.outputs.page_url || steps.deploy_attempt1.outputs.page_url }}`.

Safety: a failed metadata read never creates a deployment, and the dedupe block leaves exactly one
`github-pages` artifact, so attempt 2 cannot collide on the `github-pages` environment.

## 4. Verification

Pre-merge: `actionlint` on the file rc=0; `tools/silent_continue_on_error.py --verify` rc=0
(141→140 silent, 43 annotating); 10 YAML structure assertions PASS (ids, `if` conditions, fatal-ness,
env fallback, ordering, exactly two deploy-pages steps). PR checks: actionlint x2, lint-masking,
guard x3, gitleaks, conflict-marker-scan, schedule-guards, scan-new-additions all pass.
(`CI Tests` does not run on workflow-only changes — its `pull_request.paths` filter is Python-only by
design.)

Runtime proof — `workflow_dispatch` run **48735399286** on merge commit `896beed8`, success, 3m46s:

```
07:23:17.9701359  Artifact github-pages has been successfully uploaded! Final size is 54034648 bytes. Artifact ID is 16496581485
07:23:18.7352631  attempt 1/15: 1 'github-pages' artifact(s) visible
07:23:18.7353817  REST artifact index reports 1 'github-pages' artifact(s); deploy-pages reads the separate Twirp ArtifactService index, ...
07:23:19.2226256  [step: Deploy to GitHub Pages (attempt 1)] Fetching artifact metadata for "github-pages" in this workflow run
07:23:19.5360030  Found 1 artifact(s)
07:23:20.0786886  Created deployment for 896beed8..., ID: 896beed8...
07:23:26.2868533  Reported success!
07:23:27.2255618  Deployment to GitHub Pages verified (200 on both assets).
```

Step list of that run: step 17 `Deploy to GitHub Pages (attempt 1)` success, step 18
`Deploy to GitHub Pages (attempt 2 - retry after artifact-index lag)` **skipped**, step 19
`Verify deployment` success. Both the step names and the new log line postdate the merge, so this run
proves the new code executed — not merely that the badge is green.

## 5. Scale and what is NOT fixed

Last 300 runs of this workflow: 22 non-green = 7 `Deploy to GitHub Pages` (this class), 6
`Checkout repository` (2026-12-05 cluster, separate defect, not touched), 9 cancelled.
7613 runs total, so this class recurs; expected residual after the fix is only the case where the
Twirp index lags for more than ~1 min across both attempts.

Not addressed here:
* the `Checkout repository` failure cluster of 2026-12-05;
* the "critical pack check is a warning, not a gate" observation from the 2026-12-10 review
  (`_site/riseoftheclaw/data/live_competition.json` etc. can be missing while the deploy ships green);
* `torontoevent-deploy-riseoftheclaw.yml` (the FTP twin) — unrelated failure mode, needs an owner
  decision on retry budget (see the 2026-12-11 rapid-validation review).
