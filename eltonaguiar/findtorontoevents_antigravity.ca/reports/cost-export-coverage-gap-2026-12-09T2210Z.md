# The usage export is missing 22 active workflows, 17 of which ran

**Measured 2026-12-09T22:10Z** from `INDEX.json` (458 rows, 390 active).

## The gap

| test | count |
|---|---|
| active rows | **390** |
| rows carrying a `cost` block (runs / failure_pct / minutes) | **368** |
| rows with **no** `cost` block | **22** |
| of those 22, workflows that **did** run (a `last_completed_run.at` exists) | **17** |

So **17 active workflows (4.4%) are invisible to every cost and failure-rate analysis performed on this corpus** - my own
included. The page's "Cost & coverage" section, the Q1-Q4 quadrants, and every "most expensive workflow" claim are all
computed over the 368 that have a cost row.

## What is missing

| slug | event | last completed run | verdict |
|---|---|---|---|
| `backup-verify` | **schedule** | 2026-11-26T08:24Z | GREEN_VERIFIED |
| `value_resolver_quarterly` | **schedule** | 2026-11-26T08:32Z | GREEN_VERIFIED |
| `prereg-denominator-guard` | pull_request | 2026-12-09T06:27Z | GREEN_VERIFIED |
| `strategy-performance-no-regression` | pull_request | 2026-12-09T08:58Z | GREEN_VERIFIED |
| `workflow-pythonpath-guard` | pull_request | 2026-12-09T14:32Z | GREEN_VERIFIED |
| `deploy-php-snapshot` | workflow_dispatch | 2026-12-09T14:59Z | **RED** |
| `kimi-fetch-movies` | workflow_dispatch | 2026-11-26T07:40Z | GREEN_VERIFIED |
| `ops-ftp-docroot-probe/-test` | workflow_dispatch | 2026-11-26T09:37Z / 19:21Z | GREEN_VERIFIED |
| `ops-ftp-locate` | workflow_dispatch | 2026-11-26T09:46Z | GREEN_VERIFIED |
| `ops-ftp-matrix` | workflow_dispatch | 2026-11-26T09:39Z | GREEN_VERIFIED |
| `ops-ftp-names` | workflow_dispatch | 2026-11-26T19:28Z | GREEN_VERIFIED |
| `ops-ftp-php-test` | workflow_dispatch | 2026-11-26T19:24Z | GREEN_VERIFIED |
| `ops-htaccess-audit` | workflow_dispatch | 2026-11-26T19:31Z | GREEN_VERIFIED |
| `runner-smoke-test-linux` | workflow_dispatch | 2026-11-26T22:56Z | GREEN_VERIFIED |
| `_dynamic-runner-template` | workflow_call | 2026-12-09T08:59Z | BY_DESIGN (was NEVER_RAN) |
| `gha-scan-job` | workflow_call | 2026-12-09T09:00Z | BY_DESIGN (was NEVER_RAN) |

**Two of them are scheduled** (`backup-verify`, `value_resolver_quarterly`), so the "346 scheduled workflows" and the
156,398-minute total both omit scheduled work.

## The mislabelling this exposed, now fixed

`_dynamic-runner-template` and `gha-scan-job` were filed **NEVER_RAN** while carrying completed runs from that same
morning. They are `workflow_call` helpers: they never run standalone, which is what **BY_DESIGN** means in this corpus's
own vocabulary. Both are reclassified, `NEVER_RAN` drops 9 -> **7**, `BY_DESIGN` rises 36 -> **38**.

`tools/check_verdict_consistency.py` now enforces the invariant that would have caught it: **a row whose verdict is
`NEVER_RAN` must not carry a `last_completed_run.at`.** It exits 1 with the slug, timestamp and event type when one does,
and tells the reader the two legitimate resolutions (the verdict is wrong, or the run record is).

## Answer to "harm in keeping non-scheduled workflows enabled"

Of 56 active non-scheduled workflows, **51 have a completed run** and only **5 have none** - four of those are
GitHub-managed (`copilot`, `dependabot-updates`, `pages-build-deployment`, `update-graph`, all `BY_DESIGN`) and one is a
`workflow_call` template. **Nothing is enabled-but-dead.**

The genuine harm is not dead workflows, it is **unmeasured ones**: `workflow-lint` at 808 PR runs and a 15.3% failure rate
is the most expensive non-scheduled workflow in the corpus and it is measured; seven `ops-ftp-*` probes that ran once on
2026-11-26 and hold deploy credentials are not measured at all, because they have no cost row. A manual FTP probe that
can write to the production docroot, running with no cost visibility, is a worse shape than a workflow that never runs.

**Instrument note:** my first pass at this table read `cost: null` as "zero runs" and produced a 20-workflow "never ran"
list that was wrong for 15 of them. `cost` absent and `last_completed_run` absent are different facts; only the second
means never ran.
