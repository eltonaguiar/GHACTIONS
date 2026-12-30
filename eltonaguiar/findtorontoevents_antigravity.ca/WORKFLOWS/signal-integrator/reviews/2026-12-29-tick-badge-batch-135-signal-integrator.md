# Badge batch 135 - signal-integrator

- **Verdict:** GREEN_VERIFIED
- **Run:** [52653802337](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52653802337) (latest completed, conclusion success)
- **Reviewed:** 2026-12-30T02:25:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint (`/actions/workflows/signal-integrator.yml/runs?branch=main`); log read from the run-zip endpoint (`/actions/runs/52653802337/logs`) and checked against the step conclusions of `/actions/runs/52653802337/jobs`.

## Mechanism

Integrated real output: 25 sources scanned, 132 loaded, 37 passed, 40 filtered, 54 dupes, 0 blocked; 40 new picks integrated and the report (305 insertions / 263 deletions) committed and pushed after a rebase. Two sources are skipped by config (BLOCKED_SOURCE_SYSTEMS) - intended, not failures.

## Cited runtime evidence (verbatim)

```log
2026-12-30T01:24:08.2377472Z   [INTEGRATOR] Scanned 25 sources: 132 loaded, 37 passed, 40 filtered, 54 dupes, 0 blocked
2026-12-30T01:24:08.2389302Z [INTEGRATOR] New picks to integrate: 40
2026-12-30T01:24:13.9835085Z Pushed successfully on attempt 1
```

## What the next run must show

The same scan summary with `0 blocked` and a successful push of the report.
