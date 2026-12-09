# Fix record — FTP publishers must not cancel themselves — 2026-12-09 (wakeup 9)

## Correction to my own previous report
I wrote that `deploy-findcryptopairs-ftp.yml` "declares no `concurrency:` group". **That was wrong.**
It has one. I had read only the `on:` block and asserted the rest. Reading the file properly:

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```

The finding survives, inverted: the group exists, and it is the dangerous shape for a publisher.

## The defect
Two workflows deploy a live site over FTP and both used `cancel-in-progress: true`:

| workflow | runs (all time) | trigger |
|---|---|---|
| `deploy-findcryptopairs-ftp.yml` | 8,295 | `workflow_run` on NOW Scanner (2/hour) + 6-hourly cron + push |
| `deploy-battleground-ftp.yml` | 5,148 | hourly cron + `workflow_run` + push |

Two distinct losses, and the second is the one that hides:

1. **A newer trigger cancels the RUNNING upload.** The step uploads `index.html` and `app.js` and
   then `data/*.json` in sequence — a cancel between those leaves a half-updated site.
2. **`queue` defaults to `single`, so a newer trigger REPLACES a pending run.** The replaced run
   never creates a job, so **nothing reports a failure**. This is documented in
   `tests/test_concurrency_queue_policy.py`, which is where I learned that
   `cancel-in-progress: false` alone protects only the running run and says nothing about the
   pending slot.

## The change
Landed `a9cb30bd` (`deploy-findcryptopairs-ftp.yml`) and `ac10fde1` (`deploy-battleground-ftp.yml`):

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: false
  queue: max
```

`false` keeps the running publish alive; `queue: max` keeps the pending slot instead of letting a
newer trigger silently replace it.

## Validation
- Both files re-read through the **contents API** (not raw CDN): `concurrency` =
  `{'group': '...', 'cancel-in-progress': False, 'queue': 'max'}`, YAML parses.
- Applied the policy test's own forbidden pair (`queue` + `cancel-in-progress: true`) to both docs:
  **not violated** in either.
- Expression groups are explicitly out of scope for the shared-literal test, so this cannot trip
  `test_shared_literal_groups_raise_the_pending_ceiling`.
- No test pins the old value (code search under `tests/`: **0 hits** for either filename).
- **Fresh run `48226239685` on head `ac10fde1`: success.** All steps green, including both FTP
  deploys — so GitHub accepted `queue: max` (an invalid workflow key fails at validation and never
  reaches a job) and the deploy itself still works. **Failure absent + effect present.**

## What was NOT changed, deliberately
`now-scanner` at 2 runs/hour is the cadence the findcryptopairs deploy inherits. Cutting that is a
**product** decision about how fresh the published surface must be, not a CI defect — so it stays,
and the redundancy it creates is now documented rather than silently "optimized" away.
