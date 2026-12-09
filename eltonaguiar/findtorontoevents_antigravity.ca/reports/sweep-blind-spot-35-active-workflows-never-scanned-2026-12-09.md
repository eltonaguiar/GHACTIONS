# The sweep's blind spot: 35 active workflows it never scanned, and why they are not one thing — 2026-12-09 (wakeup 80)

The sweep publishes the rule it follows: *"every **schedule-triggered** workflow plus every **high-run** (≥50 runs) and **long-run** (avg ≥30 min/run) workflow"*, and its inventory claims `swept: 365` of `workflows_total: 442`. Measured against the live registry, the gap is bigger and of two different kinds.

## How the gap was computed
- Live registry: **434 workflows, 385 active, 49 `disabled_manually`** (`/actions/workflows`, 5 pages).
- Sweep rows: **365**, keyed by file slug.
- Join by `path == .github/workflows/<slug>.yml` — **not** by display name (`ai-tournament-pipeline`'s name is `AI Tournament Pipeline — Daily Picks + DB Ingest`; joining on name is how I first got this wrong).
- Result: **39 active workflows are absent from the sweep**. Four are `dynamic/` GitHub-managed entries (`copilot`, `dependabot-updates`, `update-graph`, `pages-build-deployment`) which cannot be swept and should not be counted; **35 are real files**.

## Of the 35, twelve have not run in seven days
| workflow | trigger | reading |
|---|---|---|
| `_dynamic-runner-template` | `workflow_call` | reusable — never runs on its own |
| `_schedule-fields` | `workflow_call` | reusable |
| `gha-scan-job` | `workflow_call` | reusable |
| `ops-ftp-docroot-probe` | `workflow_dispatch` | manual probe |
| `ops-ftp-docroot-test` | `workflow_dispatch` | manual probe |
| `ops-ftp-locate` | `workflow_dispatch` | manual probe |
| `ops-ftp-matrix` | `workflow_dispatch` | manual probe |
| `ops-ftp-names` | `workflow_dispatch` | manual probe |
| `ops-ftp-php-test` | `workflow_dispatch` | manual probe |
| `ops-htaccess-audit` | `workflow_dispatch` | manual probe |
| `runner-smoke-test-linux` | `workflow_dispatch` | manual probe |
| `strategy-performance-no-regression` | `pull_request` + `paths` | **should have run — did not** |

Eleven are correct at zero: three are reusable components and eight are dispatch-only debug tools. **Assessed harm of keeping them enabled: none** — they cost no runner time and no check-run noise, because nothing triggers them. Disabling them would buy nothing except a shorter inventory; deleting the `ops-ftp-*` family would remove the tools used to diagnose FTP deploys, which is a real cost.

The twelfth is the one that matters: `strategy-performance-no-regression` is `pull_request`-triggered with a `paths` filter and has **no run in seven days**. Either no PR touched those paths (benign) or the filter does not match what it intends to guard (a gate that never runs, and therefore never fails). That needs one PR opened against its paths to distinguish, and it is not something the sweep can tell you — which is precisely why it is absent from the sweep.

## The other 23 do run, and are still unswept
| workflow | runs/7d | trigger | last run |
|---|---|---|---|
| `workflow-pythonpath-guard` | **61** | push | 2026-12-09T07:15:03Z |
| `hypothesis-registry-guard` | **54** | push | 2026-12-09T00:58:42Z |
| `rapid-validation-CLAUDECODE_Feb152026` | **44** | schedule | 2026-12-09T04:27:52Z |
| `prereg-denominator-guard` | 25 | push | 2026-12-09T06:27:24Z |
| `money-ready-registry-gate` | 24 | push | 2026-12-08T21:44:52Z |
| `quant-auditor-fast-pr` | 22 | pull_request | 2026-12-09T04:38:00Z |
| `deploy-fte-index` | 18 | workflow_run | 2026-12-09T05:09:31Z |
| `deploy-fte-events-json` | 16 | workflow_run | 2026-12-09T05:09:30Z |
| `php52-compat-lint` | 15 | pull_request | 2026-12-08T21:24:58Z |
| `php52-gate` | 11 | pull_request | 2026-12-08T21:24:58Z |
| `bestiejob-page-qa`, `ueps_smoke_tests` | 10 each | push / pull_request | — |
| and 12 more with 1–6 runs | | | |

`rapid-validation-CLAUDECODE_Feb152026` is **schedule-triggered** with **44 runs in 7 days** — the sweep's own stated inclusion rule ("every schedule-triggered workflow") says it must be there, and it is not. `workflow-pythonpath-guard` at **61 runs** also clears the ≥50 high-run bar. So the sweep is not applying the rule it publishes, and the two rows that prove it are these.

## Why this matters beyond bookkeeping
The corpus's headline is a coverage claim, and the page's definitions block already concedes the evidence layer is partial. An unswept workflow is not "clean" — it is **unknown**, and the sweep's own class vocabulary has a word for that which it never used for these 35. Reporting `CLEAN_IN_WINDOW` for scanned rows while twenty-three running workflows simply do not appear invites reading the estate as more covered than it is.

## Concrete asks
1. Extend the sweep's selector to **all active workflows with ≥1 run in the window**, regardless of event type — that alone picks up the 23 above and costs no extra API (the per-workflow `total_count` is one call each).
2. Emit the unswept set explicitly as `UNSWEPT` rows rather than omitting them, so the denominator is visible.
3. Fix `strategy-performance-no-regression`: open one PR that touches its `paths` and confirm it fires, or the gate is decorative.
