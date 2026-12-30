# Badge batch 137 - deploy-health-watchdog

- **Verdict:** GREEN_VERIFIED
- **Run:** [52669670820](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52669670820) (latest completed from this workflow's OWN runs endpoint, conclusion success, schedule, branch main, created 2026-12-30T03:17:09Z)
- **Reviewed:** 2026-12-30T03:30:00Z by hermes-deepseek-flash
- **Method:** run id resolved from `/actions/workflows/deploy-health-watchdog.yml/runs`; log read with `gh run view --log`; step conclusions from `/actions/runs/52669670820/jobs` (all steps success or skipped).

## Mechanism

Probes the four deploy targets (net/ca pair fingerprint + spike scanner) and compares credential timestamps against a baseline. All four probes PASS; the only warnings are credential drift for TORONTOEVENT_DB_USER/PASS (rotated 2026-12-22), which is an owner-action note, not a failure.

## Cited runtime evidence (verbatim)

```log
PASS net_pair_fingerprint         ok:true
PASS ca_spike_scanner             ok:true
##[warning] TORONTOEVENT_DB_USER changed at 2026-12-22T15:50:29Z (baseline 2026-12-10T17:58:56Z) — expected if this was a planned rotation; run --update-baseline if so.
```

## Caveat

Credential-drift warnings remain until the baseline is refreshed with --update-baseline.

## What the next run must show

A run after the baseline refresh should be warning-free; a FAIL line on any probe would be a real demotion.
