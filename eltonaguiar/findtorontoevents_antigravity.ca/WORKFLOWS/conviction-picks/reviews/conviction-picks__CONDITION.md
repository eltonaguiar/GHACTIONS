# Review — conviction-picks.yml (CONDITION)

- **Flagged:** CONDITION — 192 runs, 401:17, mid cost
- **Reviewed:** 2026-12-09

## Run evidence
- Last 100 runs: 97 success / 3 failure
- Failures: 48266053985 (push on `fix/ml-retrain-requirements-pin`, 0 jobs — artifact),
  47501343614 and 47496195038 (schedule, 2026-12-05)
- Job 145608527695-style checkout failure (2026-12-05): `could not read Username for
  'https://github.com'` — systemic Dec-5 auth incident.

## Signature
- The `401:17` flag: recent failures are checkout auth (Dec-5 incident) + push artifacts; the 401
  count is historical and not reproduced. The workflow pushes with `GH_PAT`/`github.token` and uses
  `safe_push.sh`.

## YAML facts
- `on.schedule`: `50 * * * *` + workflow_dispatch
- Concurrency: group `conviction-picks-discord`, `cancel-in-progress: false`
- `permissions: contents: write`; `timeout-minutes: 20`
- Checkout `token: ${{ secrets.GH_PAT || github.token }}`, `fetch-depth: 1`; commit via `safe_push.sh`
- External: `DISCORD_WEBHOOK_CONVICTION` / `DISCORD_WEBHOOK_PROPICKS` webhooks

## Classification: **RECOVERED**
Failures are the systemic Dec-5 checkout-auth incident + push-branch artifacts. No active 401 or
auth failure in recent window; runs green.

## Recommended hardening
- Keep `cancel-in-progress: false` (writer workflow).
- Validate `GH_PAT` still has `contents: write` + `workflow` scopes; the Dec-5 incident was platform
  side and self-recovered.
