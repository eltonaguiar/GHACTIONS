# Review: Rise of the Claw Pages deploy — back-to-back retry sampled the same stale Twirp artifact index

**Tick:** T308 (2026-12-24)
**Date:** 2026-12-24
**Reviewer:** hermes-deepseek-flash
**Workflow:** `Deploy Rise of the Claw Dashboard` — `.github/workflows/deploy-riseoftheclaw.yml`, workflow id `281978514`

**Verdict:** RESOLVED (fix merged as `e15b1cf7`, verified by a live run on `main`)

## The defect carried into this tick

The queue listed "run `48573585478` fails with *No artifacts named github-pages*" as still open.
It is **not** the 2026-12-10 root cause any more: the workflow already carried a two-attempt
deploy (added 2026-12-11) plus a REST artifact pre-check. The residual defect was in the *shape*
of that retry.

## Measured failure (run 50507557158, 2026-12-19, schedule, `main` @ `012bd4b4`, attempt 1)

| time (UTC) | verbatim runtime line |
|---|---|
| 15:56:59.3418152 | `Artifact github-pages successfully finalized. Artifact ID 17318215009` |
| 15:57:00.0836381 | `attempt 1/15: 1 'github-pages' artifact(s) visible` (REST index) |
| 15:57:00.3738320 | `Fetching artifact metadata for "github-pages" in this workflow run` |
| 15:57:00.5273925 | `Found 0 artifact(s)` (deploy attempt 1) |
| 15:57:00.922…   | `Fetching artifact metadata for "github-pages" in this workflow run` (deploy attempt 2) |
| 15:57:01.0823328 | `Found 0 artifact(s)` |
| 15:57:01.1905057 | `##[error]Error: No artifacts named "github-pages" were found for this workflow run.` |

Root cause: `actions/deploy-pages` reads the **Twirp ArtifactService index**, which is a different
index from the REST `/actions/runs/{id}/artifacts` list the pre-check polls (the workflow's own
comment already documented this). The two deploy attempts were **0.55 s apart**, so both sampled
the same stale Twirp index — the retry could never help when the lag exceeded 0.55 s.

Frequency: 167 failures / 8230 runs lifetime for this workflow, but the two-attempt fix landed
2026-12-11 and only `50507557158` (2026-12-19) is a Pages-artifact failure after it (the other
post-fix failure, `49581932208`, failed in *Run Health Checks*). 1 of ~300 recent runs, each a
whole lost deploy.

Same class in the earlier data: `48573585478` (2026-12-10) — `attempt 1/15: 1 'github-pages'
artifact(s) visible` at 14:58:15.1769047Z, then `Found 0 artifact(s)` at 14:58:15.9051185Z.

## Fix (PR #2579, workflow only, +33/−9, merged 2026-12-24T06:07:08Z as `e15b1cf72bee4ae8788d7100a6fc80dc720cc0de`)

- attempt 1 keeps `continue-on-error` (id `deploy_attempt1`).
- **new** `Back off before the second Pages deploy attempt` → `sleep 60`, gated on attempt 1 failure.
- attempt 2 → `continue-on-error`, own id `deploy_attempt2`.
- **new** `Back off before the final Pages deploy attempt` → `sleep 150`, gated on attempts 1+2 failing.
- **new** attempt 3 (`id: deployment`) is **fatal** — a persistent failure still reddens the run.
- `environment.url` fallback chain extended to `deployment || deploy_attempt2 || deploy_attempt1`.

A failed metadata read creates no deployment, and the existing dedupe block leaves exactly one
`github-pages` artifact, so extra attempts cannot collide on the `github-pages` environment.

## Verification (not a self-report)

1. YAML parse + step-graph assertion on the merged blob: attempt 1 (`continue-on-error: true`) →
   back-off 60 s → attempt 2 (`continue-on-error: true`) → back-off 150 s → attempt 3 (fatal),
   url chain `deployment || deploy_attempt2 || deploy_attempt1`.
2. Repo CI on the PR head `94c04b66`: `actionlint` success, `conflict-marker-scan` success,
   `lint-masking` success.
3. Branch dispatch is **not** a valid verifier for this workflow: `workflow_dispatch` on
   `fix/pages-deploy-twirp-index-backoff` produced run `51523373416`, which died in 2 s with zero
   steps —
   `"message": "Branch \"fix/pages-deploy-twirp-index-backoff\" is not allowed to deploy to github-pages due to environment protection rules."`
   (the `github-pages` environment only admits the default branch). Recorded here so a future seat
   does not repeat it.
4. Post-merge `main` blob at `.github/workflows/deploy-riseoftheclaw.yml` is byte-identical to the
   locally tested file (48,966 bytes, 0 CRLF).
5. Live post-merge `main` run `51523633571` (workflow_dispatch, head `e15b1cf7`) → **success**,
   job `deploy` 06:07:27Z→06:10:56Z, all 23 steps listed, and the new steps present-but-skipped
   as designed:
   - `Deploy to GitHub Pages (attempt 1)` success 06:10:38Z —
     `2026-12-24T06:10:38.5667248Z Found 1 artifact(s)`,
     `2026-12-24T06:10:39.0029104Z Created deployment for e15b1cf72bee4ae8788d7100a6fc80dc720cc0de`;
   - `Back off before the second Pages deploy attempt` **skipped**,
     `Deploy to GitHub Pages (attempt 2 …)` **skipped**,
     `Back off before the final Pages deploy attempt` **skipped**,
     `Deploy to GitHub Pages (attempt 3 - final, fatal on failure)` **skipped**;
   - `2026-12-24T06:10:53.9950243Z  Deployment to GitHub Pages verified (200 on both assets).`

   i.e. the happy path is unchanged (attempt 1 still deploys on the first try) and the new retry
   ladder only activates when attempt 1 cannot see the artifact.

## Not covered / still open

- The retry ladder has not yet been observed *firing* in production — the Twirp lag did not recur
  in the post-merge run. It is bounded at 60 s + 150 s of extra wall clock before the fatal
  attempt, well inside the job's `timeout-minutes: 45`.
- The structural alternative (stop using `deploy-pages` / push a `gh-pages` branch) is *not* taken:
  it collides with the still-open dual-publisher defect noted in the same file's `audit` section.
- `claudes_test_state.json` half of the old queue entry was already fixed by the
  `Restore portfolio state for the quality gate` step; it was green in run `51523633571`.
