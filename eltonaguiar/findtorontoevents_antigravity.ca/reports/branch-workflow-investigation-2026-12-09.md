# Branch / workflow investigation - 2026-12-09

Question: for every GitHub Action **not on `main` or `gh-pages`** - should it be pushed, or left?
And do we need those other branches at all?

## Counts (measured over all remote branches)

| Metric | Value |
|---|---|
| Remote branches scanned | 537 |
| Already merged into main | 15 |
| Unmerged | 522 |
| Branches whose workflow set differs from main | 506 |
| Distinct workflow paths not on main | 84 (472 counting residue variants) |
| gh-pages branch | present, last commit 2026-12-09 00:45Z |

## Key finding: "differs from main" is mostly history, not pending work

517 branches share the same old base (oldest branch date 2026-06-05) and were all
touched around 2026-12-09. Their workflow folders contain **files that main has since
deleted or renamed** - `.disabled`, `.retired`, `.draft` residue and old copies of
workflows that still exist on main under the same name. That is why the raw "unique
workflow" count is huge and why it is the wrong signal for "should this be pushed".

The only branch-only workflows that matter are the ones **live in GitHub Actions**:

| Workflow | Live state | Disposition |
|---|---|---|
| `prereg-denominator-guard.yml` | active | **MERGED** (#1723) |
| `workflow-pythonpath-guard.yml` | active | **MERGED** (#1688) |
| `ops-arm64-fleet-validation.yml` | active | **DISABLED** 2026-12-09 (no YAML anywhere) |
| `ops-laptop-ssh-setup.yml` | active | **DISABLED** 2026-12-09 (archived, one-off) |
| `ops-laptop-ssh-tunnel.yml` | active | **DISABLED** 2026-12-09 (archived, one-off) |
| `ops-laptop-wsl-addkey.yml` | active | **DISABLED** 2026-12-09 (archived, one-off) |
| `ops-laptop-wsl-probe.yml` | active | **DISABLED** 2026-12-09 (archived, one-off) |
| `queue-probe-max.yml` | active | **DISABLED** 2026-12-09 (branch deleted) |
| `queue-probe-single.yml` | active | **DISABLED** 2026-12-09 (branch deleted) |
| `mermaid-test-deploy.yml` | disabled_manually | delete (stale test, old action major) |
| `db-secret-scan.yml` | disabled_manually | delete (no YAML anywhere) |

Result: **no active workflow remains without YAML on `main`** (`tools/check_dark_workflows.py` exits 0).

## Answer: should the rest be pushed?

**No.** For every other branch-only workflow file:

- It is a **historical copy** of a file main deleted on purpose (residue), or an old
  version of a file that still exists on main. Pushing it would resurrect retired
  workflows.
- Workflows only run from the branch they are triggered on. A branch-only file does
  not affect `main` runs.
- If a branch contains real pending work, that is a **code** question handled by the
  open-PR review, not a workflow question.

## Do we need the other branches?

- **gh-pages**: yes - it is the publish target for the built site. Leave it.
- **15 merged branches**: content is already in main; safe to delete after a check.
- **522 unmerged**: mostly old work branches sharing a 2026-06-05 base. Deleting them
  is an owner decision because they may hold unmerged code. The workflow angle does
  not require any of them.
- **Cleanup candidates (workflow-identical to main, >30 days old)**: 0 - every
  unmerged branch differs in its workflow folder, so none is "trivially safe" by that
  test alone.

## Recommendation

1. Keep `main` and `gh-pages`.
2. Delete branches only when their code is merged or abandoned - one decision per
   branch, not a bulk delete. The 15 merged ones are safe to start with.
3. Do not push branch-only workflow files to main; the live Actions set is now fully
   represented on main or deliberately disabled.
4. Re-run `tools/check_dark_workflows.py` after any branch cleanup to prove no live
   workflow lost its YAML.
