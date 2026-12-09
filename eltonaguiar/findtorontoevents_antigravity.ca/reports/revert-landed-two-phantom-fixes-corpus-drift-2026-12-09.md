# Revert landed; two "fixes" were phantoms from a stale corpus — 2026-12-09 (wakeup 13)

## 1. The revert is on main and verified
`1ddfb437` restores `'*.json'` in `conflict-marker-check.yml`'s `push.paths` and replaces my
misleading comment with the reason it has to stay. Read back through the contents API:
`'*.json' in push.paths -> True`, and the stale comment string is gone.

## 2. Two fixes I nearly landed did not exist
From a **structural census of the stored corpus** I concluded that
`torontoevent-backtest-and-deploy(-ROOCODE)` had no `concurrency` and no `timeout-minutes`, and that
`deploy-pages.yml` had no timeout. Checked against **main** before landing:

| claim (from corpus) | state on main |
|---|---|
| `torontoevent-backtest-and-deploy` has no concurrency | **has it** — `group: ${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false` |
| …has no timeout | `backtest` job has **`timeout-minutes: 90`** |
| `deploy-pages.yml` lacks a timeout | **the file does not exist on main** (404) |

Also: the corpus entry is `torontoevent-backtest-and-deploy-roocode`; main's file is
`torontoevent-backtest-and-deploy.yml` with a **different job set** (`schedule-fields` + `backtest`
vs the corpus's single `backtest-ROOCODE`). Nothing was landed. Two wrong commits avoided only
because the patch anchor failed to match — which is luck, not method.

## 3. The underlying problem: the corpus is complete but not current
The corpus states *"Workflow YAML stored 442/442 … Extracted from `origin/main@92f20c3`"*. Both halves
are true and together they mislead: the capture is **100% of one commit**, and main has moved far
since.

Measured drift between corpus slugs and `.github/workflows` on main **today**:

| | count |
|---|---|
| corpus entries | 455 |
| workflow files on main | **422** |
| **on main, absent from corpus** | **2** (`rapid-validation-CLAUDECODE_Feb152026`, `workflow-pythonpath-guard`) |
| **in corpus, deleted from main** | **35** |

The 35 deleted-since-capture include `deploy-pages`, `forward-test-daily`, `mysql-q001-sync`,
`ml-gatekeeper-ab-bootstrap`, `ml-battleground-{a,b,c,abc-pilots}`, `ops-laptop-*`,
`ops-arm64-fleet-validation`, `db-secret-scan`, `kimi-fetch-movies`, `mermaid-test-deploy` and more.
**8% of the corpus describes files that no longer exist.**

**Consequence:** any structural claim computed over `WORKFLOWS/*/latest/workflow.yml` — "N workflows
lack a timeout", "M publishers have no concurrency", "K workflows use continue-on-error" — describes
**commit 92f20c3, not the repo**. Two of mine were wrong in the same direction. Reads that do not
cost quota (`raw.githubusercontent`, contents API single files) must confirm any structural claim
before it becomes a commit.

## 4. What survives from the census (still worth stating, as corpus-scoped)
- `permissions: write-all` — **0** workflows. Good, and unlikely to have regressed.
- `continue-on-error: true` is used in **71** workflows, top: `sports-betting-refresh` 41,
  `audit-dashboard` 35, `social-prediction-tracker` 29. `sports-betting-refresh` is disabled, so its
  41 cost nothing.
- Two workflows that *can never run* because their `on:` is empty (`mysql-q001-sync`,
  `ml-gatekeeper-ab-bootstrap`) — and both have since been **deleted** from main, which is why the
  corpus still lists them.

## 5. Cost of this cycle
I burned the whole 5,000-point API budget earlier and spent ~25 minutes of wall clock waiting for the
reset to perform a one-line revert. The lesson is not "call fewer endpoints" — it is that the budget
must be spent in an order where **the undo fits**: perform reversible reads first, mutate last, and
never spend the last 200 points before a write you might need to reverse.
