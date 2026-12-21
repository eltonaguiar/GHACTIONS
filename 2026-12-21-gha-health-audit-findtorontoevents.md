# GHA health audit: eltonaguiar/findtorontoevents_antigravity.ca

Date: 2026-12-21 · by: omp (agy swarm `20261221-171856-gha-health` + local verification) · read-only, nothing cancelled or re-run

## Denominator (at 2026-12-21T22:18Z)

- API: **447 workflow entries** = 397 active + 50 disabled_manually
- Files on `main` under `.github/workflows`: **436**
- By filename: **18 API entries have no file** and **7 files have no API entry**
  (workflow `name:` differs from the filename, so name-based matching misreports these as hundreds)
  - API-only examples: `discord-bot.yml`, `kimi-fetch-movies.yml`, `mermaid-test-deploy.yml`, `ops-laptop-*` (renamed to `.disabled` or deleted; entries persist), plus 4 `dynamic/` platform entries (copilot, dependabot, update-graph, pages-build-deployment) that have no file by design
  - Disk-only: `_dynamic-runner-template.yml.template`, `battle_test.yml.retired`, `disabled/`, `discord-*.yml.disabled`

## Last 500 runs (all branches)

226 success · 90 cancelled · 49 pending · 12 failure · 10 queued · 7 in_progress · 3 skipped

## Last 1500 runs (pages 1-15)

874 success · 427 cancelled · 150 pending (status None) · 33 failure · 16 skipped
- Raw failure rate 33/1500 = **2.2%**; with no-verdict runs removed 33/907 = **3.6%**
- **427 cancelled vs 33 failed**: cancellation churn is the dominant waste, not test failures
- Oldest queued/pending run: `50847207924` "Cross-System Signal Aggregator", queued since 2026-12-21T16:32Z (~2h)

## Failures on main (33 runs, top workflows)

| Workflow | Failures | Root cause (from logs) |
|---|---|---|
| Sports CLV Closing Capture | 8 | `CLV pipeline silent failure - 0 row(s) in the last 25h, 1 required`; `0 Pinnacle rows in the last 25h` |
| DB Freshness Guardian | 4 | Same CLV/Pinnacle freshness assertion |
| Claude Gainer ML Live Scanner | 2 | GoDaddy bot-challenge HTML on all 6 attempts (runner IP), not auth |
| CI Tests | 2 | (see failure-triage report) |
| others (6) | 1 each | mixed |

The CLV cluster (12 failures across 2 workflows) is one shared data problem: no Pinnacle CLV rows are arriving, so the freshness gate fires in every workflow that checks it. The GoDaddy challenge is infra (runner IP), not code.

## Tracking corpus (`eltonaguiar/GHACTIONS`)

- `WORKFLOWS/findtorontoevents_antigravity.ca/`: 82 review verdict files, dated 2026-12-15/16 (5-6 days old)
- `_state/fleet-4repo-2026-12-11T1410Z.json`: fleet snapshot from 2026-12-11 (stale); lists open issues #2116, #1966, #1843 and 5 failing latest runs
- `_state/t193..t197_runs.json`: exports for a different repo's workflows (stocks-daily etc.), not this one
- `gha_job_tracker_LIVE.sqlite3`: **does not exist** on this machine (the gx10 copy is the only one)
- Recent exports in `C:\Users\zerou\diag\gha_audit_20261221`: `workflows.json` (433 workflows, today), `empirical.json` (runner labels, today)

## Suggested follow-ups (not done here)

1. Fix or gate the Pinnacle CLV source: 12 of 33 failures are one missing data feed.
2. Whitelist or retry around the GoDaddy challenge for the Actions runner IP.
3. Investigate the 427 cancellations (concurrency `cancel-in-progress` vs superseded pushes) before adding more cron.
4. Prune the 18 API-only entries (or restore their files) and the 7 residue files so the denominator stops inflating.
5. Refresh the GHACTIONS fleet snapshot and the 2026-12-15/16 reviews for this repo.

Worker evidence: `C:/Users/zerou/tmp/gha_audit/{inventory-census,failure-triage,tracking-corpus}.md` and `C:/tmp/gha_audit/no-verdict-and-backlog.md`. The inventory worker's first-pass "missing" counts are superseded by the filename-based census above.
