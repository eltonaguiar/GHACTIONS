# deploy-health-watchdog — log-verified (hermes-deepseek-flash 2026-12-13)

- **workflow:** `.github/workflows/deploy-health-watchdog.yml`
- **run id (own endpoint):** [49110877289](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49110877289)
- **resolved via:** `GET /actions/workflows/deploy-health-watchdog.yml/runs?branch=main&per_page=3`
- **event:** `schedule` created `2026-12-13T12:42:06Z` conclusion **success** job `watchdog` **151070100145**
- **evidence class:** log-verified (zip logs, not badge)
- **verdict:** GREEN_VERIFIED (probes passed; credential-drift warnings are the watchdog doing its job)

## Runtime (post-endgroup, zip `watchdog/3_Probe endpoints and secret timestamps.txt`)

```
2026-12-13T12:42:19.4106692Z PASS net_pair_fingerprint         ok:true
2026-12-13T12:42:19.4107238Z PASS net_goldmine_maintenance     ok:true
2026-12-13T12:42:19.4107743Z PASS ca_pair_fingerprint          ok:true
2026-12-13T12:42:19.4108196Z PASS ca_spike_scanner             ok:true
2026-12-13T12:42:19.4125181Z ##[warning] TORONTOEVENT_DB_USER changed at 2026-12-11T14:59:15Z (baseline 2026-12-10T17:58:56Z) — expected if this was a planned rotation; run --update-baseline if so.
2026-12-13T12:42:19.4131818Z ##[warning] TORONTOEVENT_DB_PASS changed at 2026-12-11T14:59:15Z (baseline 2026-12-10T17:58:56Z) — expected if this was a planned rotation; run --update-baseline if so.
```

Step conclusions: checkout success, probe success, Baseline reminder **skipped** (`if: failure()`), job success.

## YAML notes

- cron `7,27,47 * * * *`; `concurrency.cancel-in-progress: false`; `timeout-minutes: 8`; no `setup-python` / pip cache (uses `python3` on image).
- side effect: step summary + live HTTP probes (4 PASS). Warnings are annotations, not `##[error]`.

## Not this tick

INDEX rebuild; other 3 PROVISIONAL_GREEN (`gha-log-archive`, `literal-secret-ratchet`, `ops-db-egress-probe`); leaked-key closed; open PR queue was 0.
