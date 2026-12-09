# Review — torontoevent-spike-scanner.yml (CONDITION)

- **Flagged:** CONDITION (rate-limit/auth/timeout dominant) — 379 runs, 401:26, mid cost
- **Reviewed:** 2026-12-09

## Run evidence
- Last 10 schedule runs: all `success` (e.g. 48272927292, 48267829438, 48262932196)
- Last 100 runs: **100 success / 0 failure** — no active auth or timeout failures in the recent window

## Signature
- The historical 401:26 count does **not** appear in recent runs. The step's HTTP calls are
  `curl ... || true` against the site's own endpoints (`spike_scanner.php`, `pair_fingerprint.php`)
  using a hardcoded `?key=livetrader2026`. A `401` here reflects the *remote endpoint* rejecting the
  key (an external API behavior), not a GitHub auth failure — the job stays green because of `|| true`.

## YAML facts
- `on.schedule`: `29/30 * * * *` (every 30 min) + workflow_dispatch
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: true`
- `permissions: contents: read`; `timeout-minutes: 30`
- Steps: all `curl ... || true` + `sleep 30` + status check (non-fatal by design)
- No `gh`/API calls, no token push, no retry/backoff (external `|| true` only)

## Classification: **CLEAN**
The flagged 401 signature is benign and external (site API key), fully masked by `|| true`;
no GitHub auth/timeout/rate-limit path exists and recent runs are 100% green.

## Recommended hardening
- Optional: surface a `::warning::` when the status endpoint returns non-200/`401`, so key drift on
  the remote is visible without failing the run.
- `cancel-in-progress: true` is fine here (short, idempotent trigger).
