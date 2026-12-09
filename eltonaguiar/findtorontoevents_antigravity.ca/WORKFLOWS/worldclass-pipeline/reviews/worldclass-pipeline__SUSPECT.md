# Review stub — worldclass-pipeline.yml

**Status:** SUSPECT — reviewed. **Verdict:** Recovered — masked DB-failure bug was surfaced (continue-on-error removed); current schedules green.

> ⚠️ **Overlap note:** `worldclass-pipeline__FAIL.md` (another agent) already documents the 12/08 masked on-chain DB failure (run 47915052033). This SUSPECT stub agrees and overlaps on that root cause; the FAIL stub is the canonical record for that incident.

## Trigger / config
- Triggers: `schedule` daily 20:45 UTC (weekdays) + weekly 15:08 UTC (Sunday), `workflow_dispatch` (steps input).
- Reusable `schedule-fields` job (`_schedule-fields.yml`) guards the Sunday-only gate.
- Jobs: `regime` (15m, needs…), `alphas` (15m, TA-Lib build), `bundles` (10m), `intelligence` (20m, many optional enrichment scripts), `validate` (25m, Sunday-only if), `summary` (30m, if always()).
- Permissions: none declared (defaults). Concurrency `${{ github.workflow }}-${{ github.ref }}`, cancel-in-progress **true**.
- `SM_ADMIN_KEY: livetrader2026` is hard-coded (secret-like literal in repo).

## Signal
- ~11 runs, ~11.8 min avg.

## Evidence
- Recent schedules (12/08 20:45; 12/08 dispatches) success. 12/08 push failures (runs 47915052033 etc.) were on `fix/gha-scheduled-failures-20261208`; YAML comment states the `On-Chain Crypto Analytics` step previously had `continue-on-error: true`, which **masked** a real DB `Access denied` failure (run 47915052033) as a successful step — now changed to explicit warning + `set -uo pipefail`.

## Root cause
- The SUSPECT signal traces to masked optional-enrichment failures (notably on-chain analytics DB auth) being hidden by `continue-on-error`. The pipeline now surfaces these as warnings while continuing.

## Recovered?
- Yes. Note: hard-coded `SM_ADMIN_KEY` literal is a credential-hygiene concern for a separate review; not the workflow failure.
