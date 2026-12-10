> **CORRECTION 2026-12-10T14:15Z:** the "4 bare push triggers" table below is WRONG. Corrected analysis: **0** active
> workflows have a bare push trigger; `ops-log-audit` is branch-scoped (`branches: [ops/log-audit]`) and `deploy-pages` is
> only present as `.disabled`. The paths-filter optimisation proposed here is WITHDRAWN - none is needed. The trigger-scoped
> finding (192/227 push vs 0/32 scheduled) is unaffected: it comes from run objects, not YAML parsing. See
> `correction-zero-bare-push-triggers-2026-12-10T1415Z.md`.

# The zero-job burst is a `push` phenomenon: 192 of 227 push runs, 0 of 32 scheduled

**Measured 2026-12-10T14:10Z.** This resolves the open question left by the 355-workflow burst: the zero-job class is
**trigger-scoped**, and it is not a workflow defect.

## Event x class, same 20-minute window

| event | RUN_NOT_STARTED | success | cancelled |
|---|---|---|---|
| **push** | **192** | 34 | 1 |
| schedule | **0** | 31 | 1 |
| pull_request | 2 | 36 | 0 |
| workflow_dispatch | 1 | 0 | 0 |
| workflow_run | 0 | 2 | 0 |

**85% of push runs in the window never started a job. Zero of 32 scheduled runs did.** Whatever rejects these runs keys off
the push trigger, not the workflow: `audit-dashboard` is active and ran 63/63 steps successfully today, yet its push run at
10:46:54Z had no jobs.

## Why a push produces ~200 runs

Parsed from the 447 stored workflow YAMLs:

| push trigger | workflows |
|---|---|
| **no `paths` filter — fires on EVERY push** | **4** (`ci`, `deploy-pages`, `ops-log-audit`, `protected-path-guard`) |
| `paths` / `paths-ignore` scoped | 58 |
| no push trigger | 385 |

~62 workflows answer a push, so **227 push runs in 20 minutes means only ~4 pushes**. Several commits landing back-to-back.

## The mechanism

The 192 zero-job runs are the pending-run replacement this repo already documents in its own workflow comments. From
`audit-dashboard.yml`:

> the pending slot defaults to `queue: single`, so a newer trigger cancels and **REPLACES the pending run (zero jobs, no
> failure reported, output silently dropped)**

Back-to-back pushes a few seconds apart queue the same 62 workflows repeatedly; all but the last in each concurrency group are
replaced. Observed conclusion here is `failure` rather than `cancelled`, which is worth stating as a difference — the *shape*
(zero jobs, `run_started_at == created_at`) matches replacement exactly.

## So: nothing to fix per workflow

- The workflows are not broken. 34 push runs **did** execute in the same window and 31 scheduled runs executed normally.
- The corpus fix is the one already shipped: `RUN_NOT_STARTED` is classified separately and must never move a verdict to RED.
- The one legitimate optimisation is scope, not count: `deploy-pages` and `ops-log-audit` fire on **every** push with no
  `paths` filter. If neither needs to run for doc-only or data-only commits, a `paths` filter removes 2 of the 62 per push.

## Method error worth recording — twice in one cycle

My first pass over the stored YAMLs found only **31** parseable workflows. Cause: **PyYAML maps a bare YAML key `on` to the
boolean `True`**, so `d["on"]` raises `KeyError` and every file was silently skipped. Reading `d.get("on", d.get(True))`
gives **447** — i.e. the first answer was 7% of the corpus.

That is twice today: the frequency census used a stale snapshot, and this used a parser blind to the `on` key. **A number
derived from parsing should be sanity-checked against a known total** — 31 against "447 rows carry a workflow.yml" would have
caught it before the report was written.
