# stepIfs / continue-on-error audit — 2026-12-09

Static read of the 8 high-skip-risk workflows (`WORKFLOWS/<slug>/latest/workflow.yml`). No API.

| Workflow | `if:` | `continue-on-error` | Assessment |
|---|---|---|---|
| `alpha-engine-live` | **42** | **11** | worst offender. 22 of 42 ifs repeat the same mode guard; 11 silent masks |
| `audit-dashboard` | 11 | **36** | most masked steps in the repo |
| `ml-model-autotraining` | 12 | 3 | one multiline `if: >` (fine) |
| `meta-strategy` | 10 | 0 | no masks |
| `ml-gatekeeper-train-ab` | 10 | 0 | no masks |
| `kimi-feb172026-live` | 9 | 0 | no masks |
| `ai-model-portfolios-daily` | 8 | 2 | small |
| `copy-trader-intelligence` | 8 | 5 | masks on the pick-write path worth a look |

## Findings

### 1. `alpha-engine-live` repeats one guard 22 times

```
if: steps.mode.outputs.mode == 'full-cycle' || steps.mode.outputs.mode == 'validate-only'
```

22 steps carry the identical expression. A single job-level `if:` (or one
`env: MODE_IS_CYCLE: ${{ steps.mode.outputs.mode == 'full-cycle' || steps.mode.outputs.mode == 'validate-only' }}`)
would give the same behaviour with one place to change. Risk today: a typo or a new
mode is added to one copy and missed in the other 21.

### 2. `alpha-engine-live` has 11 silent `continue-on-error: true`

Lines 366, 380, 390, 400, 617, 789, 823, 831, 835, 839, 854. None carries a
`# silent-ok:` or a `::warning`. The silent-step ratchet already pins them, but pinned
is not fixed: each one is a step whose failure the job will not report.

Recommended: for each, either
- add `::warning` in the step so the failure is visible in the run summary, or
- add a `# silent-ok: <reason>` comment if it is genuinely optional, or
- remove `continue-on-error` if the step should fail the job.

### 3. `audit-dashboard` masks 36 steps

That is the largest mask count in the repo. Most are optional data sources
(`pymysql`, polymarket scrape, price fetch). The *deploy* steps are the risk:

Several are `if: always()`. On their own that would deploy after a failed generator, but the
workflow also has the **deploy-freshness gate** (`tools/verify_audit_deploy_freshness.py`,
"Verify deploy freshness" step), which fails when the live payload is older than the one this
run built. So `always()` is defensible **only because** that gate exists. Do not remove the
gate while keeping `always()`.

The 36 masks should be triaged: keep the ones for optional sources, annotate them, and
remove `continue-on-error` from anything that produces the payload.

### 4. The rest are fine

`meta-strategy`, `ml-gatekeeper-train-ab`, `kimi-feb172026-live` have zero masks.
`ai-model-portfolios-daily` (2) and `copy-trader-intelligence` (5) are small enough to
review one by one.

## Correction to a peer claim

A peer summary said "Branches `fix/gha-fail19-defects-20261209` contain fixes for
18 scheduled FAIL workflows". That branch **does not exist** on origin
(`git ls-remote` empty). The nearest real branch is `fix/gha-failed-workflows-20261202`.
Do not merge or count PRs that cannot be found.

## Proposed work order

1. `alpha-engine-live` — hoist the repeated mode guard (1 PR, no behaviour change).
2. `alpha-engine-live` — annotate or remove the 11 silent masks.
3. `audit-dashboard` — annotate the 36 masks; keep the freshness gate.
4. `copy-trader-intelligence` — review its 5 masks (pick-write path).
5. Re-run each workflow and confirm the summary shows the warnings instead of silence.
