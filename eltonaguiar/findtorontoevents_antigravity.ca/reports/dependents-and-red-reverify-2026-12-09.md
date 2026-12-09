# Dependents, disable-safety, and RED re-verification — 2026-12-09 (wakeup 2)

## Headline: the repo has NO branch protection, so no gate enforces anything

```
GET /repos/eltonaguiar/findtorontoevents_antigravity.ca/branches/main/protection
-> {"message": "Branch protection has been disabled on this repository."}
required_status_checks.contexts = []   (zero)
```
This reframes the whole estate. 405 active workflows, 341 scheduled, ~156k minutes burned, and
**not one of them can block a merge or a push**. Every gate (`ci-tests`, `workflow-lint`,
`protected-path-guard`, `f821-gate`, `verification-tests`) is advisory. That is consistent with
what we keep observing and could not previously explain:
- 19 open PRs with 20+ green and unmerged — nothing forces a decision;
- `ci-tests` at 60.73% failure across 849 runs while main keeps moving;
- gates re-running ~800 times each in a window without ever gating.

Disable-safety consequence: the "required status check" blocker I listed in the spec **cannot
occur here** — there are none. The only real blockers are `workflow_call` and `workflow_run`.

## Dependents (the only thing that makes disabling unsafe here)

| target | kind | dependents |
|---|---|---|
| `_schedule-fields.yml` | workflow_call | **8 callers**: automated-reporting, claude-gainer-tracker, kimi-feb172026-live, smart-money-tracker, torontoevent-backtest-and-deploy, worldclass-intelligence, worldclass-pipeline (+self-ref) |
| `gha-scan-job.yml` | workflow_call | adaptive-trust-tuner, consensus-outcome-tracker |
| `_dynamic-runner-template.yml` | workflow_call | 1 (template self-reference) |
| `ftp-deploy` | workflow_run parent | deploy-fte-events-json, deploy-fte-index |

**Rule confirmed by data:** never disable or delete `_schedule-fields.yml` (8 workflows stop at
once, silently) or `gha-scan-job.yml` (2). Everything else in the estate can be disabled with no
runtime dependency — the cost is inventory noise, not breakage.

Parse caveat: the `workflow_run` extraction picked up prose ("ftp-deploy but this") because the
YAML stores human sentences next to the key. Only the two `ftp-deploy` edges are confirmed; the
full set needs the `on:` block parsed as YAML, not regex.

## RED re-verification: 3 of the corpus's 4 RED rows are already stale

The protocol says re-verify before acting. Live `gh run list` per workflow:

| workflow | corpus | live latest runs | verdict |
|---|---|---|---|
| `ci-tests.yml` | RED | in_progress, **cancelled**, **failure** (03:14Z) | **REAL** |
| `money-ready-snapshot.yml` | RED | **success, success**, failure | STALE — recovered |
| `torrentoevent-deploy-live-monitor.yml` | RED | **success, success, success** | STALE — recovered |
| `wsl-runner-manager.yml` | RED | **success, success**, failure | STALE — recovered |

So the real RED count is **1**, not 4. Any worklist built from the corpus's RED list today would
send an agent to fix three already-fixed workflows. This is the strongest argument for making
"re-verify against live runs" a mandatory first step rather than a guideline.

## What this changes in the spec
1. Drop "required status check" from the disable blockers — it cannot happen in this repo.
2. Add "is branch protection on?" as a top-level repo check: it decides whether any verdict in
   the corpus has *consequences*. Here none does.
3. The corpus verdict labels need a freshness stamp: `RED@<run id>` is only valid while that run is
   the latest. Store `verified_run_id` and re-check it when rendering.
