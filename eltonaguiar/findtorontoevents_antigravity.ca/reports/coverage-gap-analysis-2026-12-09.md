# Coverage gap analysis & dark workflows — 2026-12-09

## Answer: is the "missing" set a filtering bug, or did they never run?

Mostly **neither**. Three separate causes were found, only one of which is a real inventory gap:

| Cause | Count | Is it a bug? |
|---|---|---|
| Residue files (`.disabled` / `.draft` / `.retired`) — not runnable | 18 | No — correctly excluded |
| `workflow_call` helpers — never run standalone | 3 | No |
| dispatch/PR-only with no run in the window | 1 | No |
| Latest run expired (HTTP 404/410) — log unrecoverable | 3 | No — unverified by definition |
| Disabled in Actions (run was `skipped`) | 1 | No |
| **Live in Actions but no YAML on `main` — "dark workflows"** | **11** | **Yes — inventory gap** |
| GitHub-managed dynamic workflows (copilot / dependabot / pages) | 4 | No — not YAML |

Net: the corpus's own log collection did **not** drop workflows. It did miss **11 workflows that are registered in GitHub Actions but whose YAML is not on `main`** — they live on side branches or were removed.

## Live Actions inventory vs corpus

- Live Actions workflows: **434** — 422 active, 12 `disabled_manually`
- Corpus entries: **442**
- Live workflows absent from corpus: **15** (11 dark + 4 dynamic system)
- Corpus entries not present in live Actions: **23** (residue / renamed / disabled files)
- Of the 442, **416** now have at least one retained log (26 have none, reasons above)

## Dark workflows (live in Actions, no YAML on `main`)

| Workflow | Where the YAML lives | Action |
|---|---|---|
| `mermaid-test-deploy.yml` | `origin/swarmmethodquality-v4` | merge or delete |
| `ops-laptop-ssh-setup.yml` | `ops/laptop-ssh` | merge or delete |
| `ops-laptop-ssh-tunnel.yml` | `ops/laptop-ssh` | merge or delete |
| `ops-laptop-wsl-addkey.yml` | `ops/laptop-ssh` | merge or delete |
| `ops-laptop-wsl-probe.yml` | `ops/laptop-ssh` | merge or delete |
| `prereg-denominator-guard.yml` | `fix/family-trials-binding` | merge or delete |
| `queue-probe-max.yml` | `probe/queue-ab-20261208` | temporary A/B probe |
| `queue-probe-single.yml` | `probe/queue-ab-20261208` | temporary A/B probe |
| `db-secret-scan.yml` | **not on any local branch** | audit — may be API-created |
| `ops-arm64-fleet-validation.yml` | **not on any local branch** | audit |
| `workflow-pythonpath-guard.yml` | **not on any local branch** | audit |

Not workflows (GitHub-managed): `dynamic/copilot-swe-agent/copilot`,
`dynamic/dependabot/dependabot-updates`, `dynamic/dependabot/update-graph`,
`dynamic/pages/pages-build-deployment`.

## What this means

1. **The 15 "missing" are not a corpus filter bug.** They are branch-only or system workflows.
2. **Dark workflows are a real repo-hygiene defect**: they run from branches, so a green badge
   there does not describe `main`, and nobody reviewing `main` will ever see them.
3. **The 3 expired runs** (`battle_test`, `protected-path-guard`,
   `strategy-performance-no-regression`) cannot be recovered — they must be re-run to be verified.
4. `ai-tournament-pipeline` is disabled manually, so its latest run is `skipped` — not a pass.

## Follow-ups

- Decide per dark workflow: merge the branch, delete the workflow, or re-create on `main`.
- Re-run the 3 expired workflows, then collect their logs.
- Add a `workflow-lint` gate that fails when Actions lists a workflow with no YAML on `main`.

Regenerate this analysis with the inventory + `gh api .../actions/workflows?paginate` snapshot.
