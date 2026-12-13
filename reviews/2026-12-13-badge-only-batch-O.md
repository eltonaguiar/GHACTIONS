# badge-only batch O 2026-12-13T14:56Z

Reviewer: hermes-deepseek-flash

Scope: the first 8 unscheduled-unverified active workflows alphabetically after `gha-log-archive` (batch N's last row). `gha-scan-job` was skipped: its YAML is a reusable body (`workflow_call` only, "GHA scan job (reusable)") with no trigger of its own, so it can never carry its own scheduled badge. Substituted the next scheduled row, `ghcopilot-paper-monitor`.

| slug | run | event | created | cited line |
|---|---|---|---|---|
| gha-quality-framework | 49109232951 | schedule | 2026-12-13T12:25:08Z | `2026-12-13T12:26:14.6805444Z Pushed successfully on attempt 1` |
| gha-queue-audit | 49109479699 | schedule | 2026-12-13T12:27:45Z | `2026-12-13T12:28:47.0246725Z Pushed successfully on attempt 1` |
| gha-skipped-run-gate | 49121543364 | schedule | 2026-12-13T14:27:46Z | `2026-12-13T14:29:42.7355506Z Artifact gha-skipped-latest-gate has been successfully uploaded! Final size is 3256 bytes. Artifact ID is 16679690851` |
| gha-stale-workflows-audit | 49070957945 | schedule | 2026-12-13T05:18:31Z | `2026-12-13T05:21:17.8673277Z Latest run >= 30.0 days ago: 2` |
| gha-summary-report | 49111983279 | schedule | 2026-12-13T12:53:29Z | `2026-12-13T12:56:14.1184422Z Deploy OK: https://findtorontoevents.ca/updates/gha-summary.html` |
| gha-workflow-audit | 49077053012 | schedule | 2026-12-13T06:31:12Z | `2026-12-13T06:35:11.2860897Z Artifact gha-audit has been successfully uploaded! Final size is 50557 bytes. Artifact ID is 16659799499` |
| gha-workflow-census | 49109599461 | schedule | 2026-12-13T12:29:03Z | `2026-12-13T12:30:17.7448851Z [main 56f016fb8] chore(gha): workflow census 2026-12-13T12:30Z [skip ci]` + `2026-12-13T12:30:20.7436694Z Pushed successfully on attempt 1` |
| ghcopilot-paper-monitor | 49121500919 | schedule | 2026-12-13T14:27:21Z | `2026-12-13T14:28:29.8421142Z Artifact ghcopilot-prospective-ledger has been successfully uploaded! Final size is 15714 bytes. Artifact ID is 16679371241` |

Verdict: 8/8 GREEN with runtime evidence — all runs `conclusion=success`, `run_attempt=1`, branch main, head SHAs: quality-framework d2f0eb5e, queue-audit 0d8c9115, skipped-run-gate f3f88a01, stale-workflows-audit 7c36b950, summary-report f4d893b3, workflow-audit e66c230f, workflow-census 4c232c46, ghcopilot-paper-monitor f3f88a01. Zero `##[error]` lines and zero Tracebacks in all eight logs.

Caveats (observed, not defects of these runs):
- gha-quality-framework's push printed the remote Dependabot banner: `GitHub found 12 vulnerabilities on ... default branch (1 critical, 3 high, 7 moderate, 1 low)`. Pre-existing repo posture, unrelated to the guard job.
- gha-workflow-census committed a 770-insertion/769-deletion rewrite of a single file — the census file churns every run rather than diffing; green but it makes every run a real commit.
- gha-stale-workflows-audit: only 2 workflows are >=30d stale and both are `disabled_manually` (db-secret-scan 190.9d failure, sports-forensics-weekly 33.9d success); the sole "never run" active file is `_schedule-fields.yml`, which is a schedule-fields helper, not a job.
