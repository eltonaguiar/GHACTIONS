# Review Stub — ml-strategy-reviver.yml (CONDITION)

**Workflow:** `ml-strategy-reviver.yml` — "ML Strategy Reviver Bridge & Standalone"
**Repo:** eltonaguiar/findtorontoevents_antigravity.ca
**Review date:** 2026-12-09
**Severity class:** CONDITION
**Flagged signature:** `permission:9` (of ~97 window runs)
**Classification:** RECOVERED

## Evidence

- **Recent runs (schedule):** last 10 schedule runs all `success` (48259945377, 48243645033, 48227442336, 48211844287, ... latest 2026-12-09T08:21Z).
- **Failing schedule runs in last ~400:** 1 — run 47498134811 (2026-12-05T08:15Z).

## Log signature (run 47498134811, job `revive`)

```
##[error]fatal: could not read Username for 'https://github.com': terminal prompts disabled
The process '/usr/bin/git' failed with exit code 128
```

Transient **git push/checkout credential failure** on 2026-12-05 — the git `permission`-class error is real but isolated to that window, matching the Dec-5 cluster. Not a persistent permission misconfiguration.

## YAML configuration

- **Triggers:** schedule `2 */2 * * *`; `workflow_dispatch`.
- **Concurrency:** group `ml-strategy-reviver`, `cancel-in-progress: false` (YAML comment notes GHA infra blip rationale).
- **Permissions:** `contents: write`.
- **Job timeout:** `timeout-minutes: 10`.
- **Steps:** checkout, setup-python, install deps, run ML strategy reviver, merge reviver picks into active_picks.json, commit + push.

## Assessment

- **Signature real?** Partially — a git credential failure occurred 2026-12-05 (permission-class). Not recurring; current runs green.
- **Current state:** green.
- **Disposition:** keep. No action required. Watch for recurrence of the push-auth failure.
