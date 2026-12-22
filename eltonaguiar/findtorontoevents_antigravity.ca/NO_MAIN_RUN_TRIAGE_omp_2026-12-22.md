# Workflows with no run on main: triage (2026-12-22T03:45Z)

By omp. Read from each workflow file on `main` and from the folder listing of `.github/workflows` on `main`. Nothing was started, merged or changed.

## Summary

| Group | Count | What it means |
|---|---|---|
| Not a file on `main` | 8 | GitHub still lists these as workflows, but no file with that name is on `main`. They were removed or renamed. They cannot run. |
| Runs on a pull request only | 3 | These are checks for pull requests. They run when a pull request changes the files they watch. No run on `main` is expected. |
| Called by other workflows | 2 | These are reusable pieces. They run when another workflow calls them. No run on `main` is expected. |
| Started by hand only | 1 | It runs when someone starts it and types a confirmation. That is by design. |
| Behind a switch that is off | 1 | It has a daily schedule, and every job waits for a repository variable to be turned on. |
| Runs only after another workflow | 1 | It deploys when its source workflow finishes with success. |

## One line per workflow

| Workflow file | On `main` as a file | How it starts | Runs on | Class | Note |
|---|---|---|---|---|---|
| `db-password-leak-guard.yml` | yes | a pull request to `main` that changes a script or workflow file | hosted | (b) | a check for pull requests. No run on `main` is expected. |
| `masking-policy-lint.yml` | yes | a pull request that changes a workflow file or the masking list | hosted | (b) | a check for pull requests. No run on `main` is expected. |
| `quant-auditor-fast-pr.yml` | yes | a pull request | hosted | (b) | a check for pull requests. No run on `main` is expected. |
| `gha-scan-job.yml` | yes | when another workflow calls it | hosted | (b) | reusable. It runs as part of the workflow that calls it. |
| `_schedule-fields.yml` | yes | when another workflow calls it | hosted | (b) | reusable. It reads the schedule that started the calling workflow. |
| `resolver-step7-apply.yml` | yes | by hand, with a typed confirmation | hosted | (a) | it writes to a database table, and it asks for the words `APPLY-SYNC` before it runs. A run would be a deliberate choice, not a test. |
| `ai-tournament-pipeline.yml` | yes | daily at 12:33 UTC, or by hand | hosted | (a) | every job waits for the variable `AI_TOURNAMENT_PIPELINE_ENABLED` to equal `true`. If it is not set, the schedule fires and nothing runs. |
| `deploy-fte-index.yml` | yes | by hand, a push to `main`, or after `Scrape events` finishes | self-hosted | (a) | it deploys only when the source workflow finished with success. |
| `db-secret-scan.yml` | no | was a pull request check | hosted | (c) | not on `main`. An earlier note records a run on a branch in June 2026. |
| `mermaid-test-deploy.yml` | no | was a push to a branch | hosted | (c) | not on `main`. It was disabled by hand before that. |
| `ops-arm64-fleet-validation.yml` | no | not read | not read | (c) | not on `main`. |
| `ops-laptop-ssh-setup.yml` | no | was a push to a branch | hosted | (c) | not on `main`. It ran on the branch `ops/laptop-ssh` in November 2026. |
| `ops-laptop-ssh-tunnel.yml` | no | was a push to a branch | hosted | (c) | not on `main`. It ran on the branch `ops/laptop-ssh` in November 2026. |
| `ops-laptop-wsl-addkey.yml` | no | not read | not read | (c) | not on `main`. |
| `ops-laptop-wsl-probe.yml` | no | not read | not read | (c) | not on `main`. |
| `queue-probe-max.yml` | no | not read | not read | (c) | not on `main`. |

The two skipped workflows asked about:

| Workflow file | Why it skips | Class |
|---|---|---|
| `ai-tournament-pipeline.yml` | every job waits for a variable to be turned on | by design. It is a switch, and the switch is off. |
| `deploy-fte-index.yml` | its job runs only when the source workflow finished with success | by design. A skipped run means the source run did not succeed. |

## What would change the picture

- For the eight files that are not on `main`: they should not be counted as workflows that failed to run. A check that lists them as unexercised is reading names GitHub kept after the files were removed. Whether to remove those listings is for the owner.
- For `ai-tournament-pipeline.yml`: if it is meant to run, the variable needs to be set to `true`. If it is not, the schedule can be removed so it stops firing for nothing.

## Limits

- The class for each workflow comes from its trigger and its job conditions. I did not read what each workflow does beyond that.
- For the eight files not on `main`, I did not find when or in which commit each was removed.
- The folder listing I read repeated some names. I used it only to say whether a name is present, and not to count files.
