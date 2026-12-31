# Badge batch 141 - audit-dashboard

- **Verdict:** RED
- **Run:** [52900237275](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52900237275) (latest completed from this workflow's OWN runs endpoint, conclusion failure, event schedule, branch main, created 2026-12-31T04:18:21Z, head 76b7b3e2, attempt 2)
- **Reviewed:** 2026-12-31 00:53:56 EST by hermes-deepseek-flash
- **Method:** run id resolved from `/actions/workflows/audit-dashboard.yml/runs` via `gh run list --workflow audit-dashboard.yml`; job log read from `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/jobs/<job>/logs`; every quoted line asserted as a verbatim substring of the raw (ANSI-stripped) log; source-echo lines rejected.

## Mechanism

Generates the audit dashboard payload from MySQL and strategy outputs, gates it (recording stamps, DSR labels, deploy freshness), commits and deploys it to GitHub Pages/FTP.

## Cited runtime evidence (verbatim)

```log
DB connect failed: (1045, "Access denied for user '***_stocks'@'68.154.54.109' (using password: YES)")
hyro_quan_bridge=skipped hyro_pick_perf=skipped hyro_ml_optimizer=skipped hyro_enhanced_scoring=skipped
UNVERIFIABLE payload artifact audit_dashboard/data/dashboard_data.json could not be read: [Errno 2] No such file or directory: 'audit_dashboard/data/dashboard_data.json'
0 error(s), 0 warning(s), 0 emitter problem(s), 1 unverifiable input(s)
##[error]published payload generated_at 2026-12-30T21:04:23.971788+00:00 is 8.3h old > 5.0h threshold
audit-deploy-freshness: FAIL - https://findtorontoevents.ca/audit/data/dashboard_data.json: published payload generated_at 2026-12-30T21:04:23.971788+00:00 is 8.3h old > 5.0h threshold
FAILED: audit_dashboard/data/dashboard_data.json not found
```

## Caveat (measured, not assumed)

RED, attempt 2 of 2. Cause chain: the stocks DB step died on MySQL error 1045 (Access denied for the *_stocks user from runner IP 68.154.54.109) — the rotating-runner-IP defect tracked in issue #1917. dashboard_data.json was then never produced, so three downstream gates failed on its absence (recording-stamp check exit 2 with 1 unverifiable input, deploy-freshness exit 1 at 8.3h > 5.0h, deploy ledger `FAILED: ... not found`), and the Hyro sub-steps all reported `skipped` and exited 1. The published audit page therefore served an 8.3h-old payload. The corpus row said GREEN_VERIFIED from a 2026-12-28 run (52255873361); that is superseded: the latest two scheduled runs (52900237275 and 52871143498) both concluded failure. It also starves audit-drift-telemetry, which skipped its forward-drift leg for the missing file.

## What the next run must show

A successful DB connect (or a loud, graceful skip) and a produced audit_dashboard/data/dashboard_data.json, with deploy freshness under the 5h threshold.
