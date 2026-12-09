# Workflow fleet review v5 — two defects fixed and verified on main (2026-12-09T14:35Z)

Repo `eltonaguiar/findtorontoevents_antigravity.ca`. Population: all 434 workflow files (389 active / 45 disabled), triggers from a PyYAML parse of `on:`. Evidence: each workflow's latest `branch=main` run and **that run's log, read**, requiring a content-bearing error line (exception name, path, HTTP status) — not the bare `Traceback` header.

## Counts

- **GREEN**: 354
- **GREEN_WITH_ERRORS**: 5
- **FAILED**: 1
- **STALE_FAILURE**: 1
- **SKIPPED**: 2
- **NO_RUN_ON_MAIN**: 9
- **IN_FLIGHT**: 17
- **DISABLED**: 45

## Fixed in this pass (was 2 of the green-with-errors set)

### `validation-gates` — the audit could never run, for two stacked reasons

| run | what the log said | what it meant |
|---|---|---|
| 48245607758 | `FileNotFoundError: dashboard_data.json not found at .../audit_dashboard/data/dashboard_data.json` | the payload is gitignored and this workflow never fetched it |
| 48318576360 | `run_anti_overfit_audit.py: error: provide at least one source_system or --top N` | after the fetch landed, argparse still rejected the call: `--json` alone is not a valid invocation |
| 48320341998 | `##[warning]audit exited 120` | with `--top 50` the audit ran and printed its JSON, then exited 120: Python's closed-pipe exit code from `| head -50` |
| **48321305102** | per-source PBO/Sharpe JSON, no warning, **rc=0** | fixed |

PRs: **#1796** (fetch step), **#1801** (`--top 50`, capture to a file, `rc=$?` from the audit, then `head`; truthful warning). Both merged; verified on `da30490d`.

Note: **#1799** carried the same `--top` change but the run block on main reverted to its original form after that merge — main carries the merge commit yet not the edit. That is why #1801 re-applies it against current main; the history alone was not evidence.

### `ab_analysis` — verification that never verified

Run 48277590561 printed `ERROR: .../dashboard_data.json missing` and then `verify_system_pf non-fatal` — green, zero verification. After #1796, run 48319803457 shows the step actually working: `targets=1 ... dash_pf=3.39 ... verdict counts: {'DB_MISSING': 1}`. The fetch fixed the blocker **and immediately exposed the next one**: `copy_trader_clones` has dashboard stats but no DB stats.

## Still green with errors (5)

- `alpha-engine-fast` — run 48301073973: `[novel/vrp_signal] Error: The truth value of a DataFrame is ambiguous (x2) + coinmetrics 403 circuit-breaker` — cause: two novel signals crash on a pandas truthiness check; coinmetrics geoblocked — action: code fix: use .empty / .any()
- `feature-signals-hourly` — run 48262131434: `##[error]All premiumIndex endpoints failed (Binance fapi + Bybit) -> 'No data retrieved. Exiting.' exit 0` — cause: both funding-rate sources dead; script exits 0 — action: external feed / needs provider fallback
- `genome-daily-pipeline` — run 48300979674: `error:The Amazon CloudFront distribution is configured to block access from your country` — cause: data downloads blocked by CDN geo policy — action: external; needs a mirror
- `refresh-top-movies` — run 48305849815: `##[error]Process completed with exit code 1. under continue-on-error (L65)` — cause: a step fails outright, masked by continue-on-error — action: remove the mask or name the failure
- `worldclass-intelligence` — run 48292246878: `403 Client Error: Forbidden, 3 retries then continue` — cause: an upstream endpoint blocks the runner — action: external; add backoff/skip

## Still failed / stale (2)

- `claude-gainer-tracker` — FAILED — run 48300841128: `Step 9 'Fail on swallowed scanner/retrain failures' -> no .joblib models in claude_gainer_ml/models/, reason=no_models`
- `branch-large-file-dup-guard` — STALE_FAILURE — run 48213939782: `latest main run failed at 02:32Z (workflow_dispatch), no newer run`

## Peer cross-checks (unchanged from v4)

- dna-mutation-cycle TypeError (NoneType > int) at alpha_engine/dna_mutation_engine.py:106 is fixed — **CONFIRMED on main** — L107 and L462 now read (t.get('pnl_pct') or 0) > 0
- ml-battleground-retrain scikit-learn>=1.9.1 was unsatisfiable on Python 3.10 and is fixed — **CONFIRMED on main** — workflow now pins python-version '3.12' with a comment citing the pip error
- workflow-lint is dead: .github/actionlint.yaml has duplicate keys so actionlint exits 3 — **PARTLY - main is clean, duplicate appears only in PR merge trees** — main .github/actionlint.yaml has 22 unique path entries, no duplicates
- live workflow state is 434 total / 385 active / 49 disabled — **REFUTED at 13:50Z** — actions/workflows: 434 total / 389 active / 45 disabled_manually
- hc-parity failed with divergent=1 — **SUPERSEDED** — latest main run 48276057930 success

## Limits

- One log per workflow (latest main run), not history.
- `STALE_FAILURE` = latest main run is red but 12 h old and has not re-run since; not counted as live.
- Two PRs merged in this pass (#1796, #1801); no other workflow file was touched.