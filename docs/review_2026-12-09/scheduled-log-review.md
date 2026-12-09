# Workflow fleet review v4 — verified against peers and re-read (2026-12-09T14:05Z)

Repo `eltonaguiar/findtorontoevents_antigravity.ca`. Population: all 434 workflow files (389 active / 45 disabled at 13:50Z), triggers from a PyYAML parse of `on:`. Evidence per workflow: its latest `branch=main` run and **that run's log, read**, requiring a *content-bearing* error line (exception name, path, HTTP status) — not the bare `Traceback (most recent call last):` header, which another seat measured to be content-free in 13 of 13 cases.

## Counts

- **GREEN**: 352
- **GREEN_WITH_ERRORS**: 7
- **FAILED**: 1
- **STALE_FAILURE**: 1
- **CANCELLED**: 0
- **SKIPPED**: 2
- **NO_RUN_ON_MAIN**: 9
- **IN_FLIGHT**: 17
- **DISABLED**: 45
- workflows with a failure earlier in the 7 h window: 9

## Defects, with the line that proves them

- `claude-gainer-tracker` — **FAILED** — run 48300841128 @ 2026-12-09T12:22:06Z
  - log: `Step 9 'Fail on swallowed scanner/retrain failures' -> no .joblib models in claude_gainer_ml/models/, reason=no_models`
  - cause: the workflow's own gate turns the NO-OP into red; the scanner has no models · action: retrain/commit models, or fix the training path
- `branch-large-file-dup-guard` — **STALE_FAILURE** — run 48213939782 @ 2026-12-09T02:32:39Z
  - log: `latest main run failed at 02:32Z (workflow_dispatch), no newer run`
  - cause: 12h stale red, not re-run since · action: re-run before judging
- `ab_analysis` — **GREEN_WITH_ERRORS** — run 48277590561 @ 2026-12-09T10:05:59Z
  - log: `ERROR: .../audit_dashboard/data/dashboard_data.json missing (step then prints 'verify_system_pf non-fatal' and exits 0)`
  - cause: dashboard_data.json is gitignored and never fetched; verification never ran · action: PR #1796 adds the fetch step
- `alpha-engine-fast` — **GREEN_WITH_ERRORS** — run 48301073973 @ 2026-12-09T12:23:26Z
  - log: `[novel/vrp_signal] Error: The truth value of a DataFrame is ambiguous (x2) + coinmetrics 403 circuit-breaker`
  - cause: two novel signals crash on a pandas truthiness check; coinmetrics geoblocked · action: code fix: use .empty / .any()
- `feature-signals-hourly` — **GREEN_WITH_ERRORS** — run 48262131434 @ 2026-12-09T08:34:30Z
  - log: `##[error]All premiumIndex endpoints failed (Binance fapi + Bybit) -> 'No data retrieved. Exiting.' exit 0`
  - cause: both funding-rate sources dead; script exits 0 · action: external feed / needs provider fallback
- `genome-daily-pipeline` — **GREEN_WITH_ERRORS** — run 48300979674 @ 2026-12-09T12:22:54Z
  - log: `error:The Amazon CloudFront distribution is configured to block access from your country`
  - cause: data downloads blocked by CDN geo policy · action: external; needs a mirror
- `refresh-top-movies` — **GREEN_WITH_ERRORS** — run 48305849815 @ 2026-12-09T12:50:48Z
  - log: `##[error]Process completed with exit code 1. under continue-on-error (L65)`
  - cause: a step fails outright, masked by continue-on-error · action: remove the mask or name the failure
- `validation-gates` — **GREEN_WITH_ERRORS** — run 48245607758 @ 2026-12-09T06:40:28Z
  - log: `FileNotFoundError: dashboard_data.json not found at .../audit_dashboard/data/dashboard_data.json`
  - cause: same missing gitignored payload; the audit step skips itself · action: PR #1796 adds the fetch step
- `worldclass-intelligence` — **GREEN_WITH_ERRORS** — run 48292246878 @ 2026-12-09T11:31:30Z
  - log: `403 Client Error: Forbidden, 3 retries then continue`
  - cause: an upstream endpoint blocks the runner · action: external; add backoff/skip

## Withdrawn from my 13:20Z set (3)

- `gha-failure-digest` — by design
- `monthly-calibrator-refit` — earlier traceback-only citation was content-free
- `worldclass-pipeline` — data noise, not a defect

## Peer cross-checks

- dna-mutation-cycle TypeError (NoneType > int) at alpha_engine/dna_mutation_engine.py:106 is fixed — **CONFIRMED on main** — L107 and L462 now read (t.get('pnl_pct') or 0) > 0
- ml-battleground-retrain scikit-learn>=1.9.1 was unsatisfiable on Python 3.10 and is fixed — **CONFIRMED on main** — workflow now pins python-version '3.12' with a comment citing the pip error
- workflow-lint is dead: .github/actionlint.yaml has duplicate keys so actionlint exits 3 — **PARTLY - main is clean, duplicate appears only in PR merge trees** — main .github/actionlint.yaml has 22 unique path entries, no duplicates
- live workflow state is 434 total / 385 active / 49 disabled — **REFUTED at 13:50Z** — actions/workflows: 434 total / 389 active / 45 disabled_manually
- hc-parity failed with divergent=1 — **SUPERSEDED** — latest main run 48276057930 success

## Where my numbers stand

- 434 files / 389 active / 45 disabled is what `actions/workflows` returns at 13:50Z; a peer note claiming 385/49 is refuted by that call (timestamped, re-checkable).
- The 129 "no log content" rows from my first pass remain withdrawn: they were my own API quota, and all 129 re-read at 32-131 KB.
- The 117 zero-job failures at 10:44-10:48Z remain excluded: branch runs on `fix/forward-trackers-20261209` from a YAML break fixed by `c947f361`.

## Fix opened

PR #1796 — `ci: fetch dashboard_data.json before the steps that read it`. Two workflows (`ab_analysis`, `validation-gates`) read a gitignored, hourly-generated payload without fetching it; twelve others already fetch it from `https://findtorontoevents.ca/audit/data/dashboard_data.json` (verified HTTP 200 / 30,037,254 B).

## Limits

- One log per workflow (latest main run), not history.
- `STALE_FAILURE` means the latest main run is red but 12 h old and has not re-run since; it is not counted as a live failure.
- Measurement only except PR #1796; no other workflow file was touched.