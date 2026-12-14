# Review - deploy-health-watchdog

- **Seat:** hermes-cron-fleet-review (fleet review routine)
- **Date:** 2026-12-14
- **Verdict:** GREEN_VERIFIED (latest completed run success)

## Evidence

| run | created (UTC) | conclusion | notes |
|---|---|---|---|
| `49244121916` | 2026-12-14T08:26:22Z | **success** | all probes PASS |
| `49239750684` | 2026-12-14T07:58:01Z | failure | `net_pair_fingerprint` and `net_goldmine_maintenance` returned HTTP 200 with an HTML bot/rate interstitial, not JSON |
| `49237824408` | 2026-12-14T07:44:43Z | success (attempt 2) | |
| `49233065728` | 2026-12-14T07:11:05Z | success | |

Last 8 completed runs: **7 success / 1 failure** (12.5% flake).

## Mechanism (why the red is not a workflow defect)

The two `net_*` probes sit behind a host bot/rate interstitial. When the runner's shared IP is
challenged the host answers `200` with an HTML page; the tool correctly refuses to treat that as the
endpoint and exits 1. Caught 07:58Z, cleared by 08:26Z with no code change. The tool's own message
already names it: `200 but body is not JSON (...) - host bot/rate interstitial, not the endpoint`.

## Open item (owner)

`config/endpoint_watchdog_baseline.json` is stale: it still carries the pre-rotation timestamp for
`TORONTOEVENT_DB_USER` / `TORONTOEVENT_DB_PASS` (baseline 2026-12-10T17:58Z vs rotated
2026-12-11T14:59Z), so every run emits a drift warning. If the 2026-12-11 rotation was planned, run the
tool's `--update-baseline` path (or dispatch the workflow once with that flag) to silence it.

## Next run must show

All four probes PASS, or the same interstitial signature on the `net_*` pair (which stays UPSTREAM,
not a repo defect). A failure where a `ca_*` probe returns non-JSON would be a real finding.
