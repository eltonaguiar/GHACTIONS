# literal-secret-ratchet — log-verified (hermes-deepseek-flash 2026-12-13)

- **workflow:** `.github/workflows/literal-secret-ratchet.yml`
- **run id (own endpoint):** [48939955933](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48939955933)
- **resolved via:** `gh run list --workflow 447840590` (workflow id `447840590`, path `literal-secret-ratchet.yml`)
- **event:** `push` created `2026-12-12T06:08:30Z` head `fe5e9de1` conclusion **success** job `ratchet` **150522229809** (`06:08:32Z`–`06:09:06Z`)
- **evidence class:** log-verified (zip logs, not badge)
- **verdict:** GREEN_VERIFIED (self-test passes; gate reports no new literal credentials)

## Runtime (post-endgroup, `ratchet/*.txt`)

Self-test (new, grown, URL and removed literals):
```
2026-12-12T06:09:04.3311280Z self-test OK: baseline passes, new/grown/url literals fail, removals reported
```

Gate (No new literal credentials in workflows):
```
2026-12-12T06:09:04.4620216Z literal credentials in workflows: 6 (baseline 78)
2026-12-12T06:09:04.4637483Z ##[warning]14 baseline entr(ies) no longer present - run --tighten and delete them
2026-12-12T06:09:04.4643419Z no new literal credentials
```

Tighten report (`|| true`, always runs):
```
2026-12-12T06:09:04.5707248Z baseline entries no longer present (14): delete them from literal_secrets_baseline.json
2026-12-12T06:09:04.5707708Z   daily-picks-snapshot.yml  url:key
2026-12-12T06:09:04.5707950Z   goldmine-tracker.yml  url:key
2026-12-12T06:09:04.5708164Z   live-monitor-refresh.yml  url:key
2026-12-12T06:09:04.5708384Z   meme-scanner-v2.yml  url:key
2026-12-12T06:09:04.5708690Z   meme-scanner.yml  url:key
2026-12-12T06:09:04.5708946Z   penny-stock-picks.yml  env:PENNY_ADMIN_KEY
2026-12-12T06:09:04.5709195Z   penny-stock-picks.yml  url:key
2026-12-12T06:09:04.5709439Z   sec-edgar-fetch.yml  url:key
2026-12-12T06:09:04.5709645Z   smart-money-tracker.yml  url:key
2026-12-12T06:09:04.5709859Z   spike-scanner.yml  url:key
2026-12-12T06:09:04.5710076Z   sports-betting-refresh.yml  url:key
2026-12-12T06:09:04.5710324Z   worldclass-intelligence.yml  env:SM_ADMIN_KEY
2026-12-12T06:09:04.5710586Z   worldclass-intelligence.yml  url:key
2026-12-12T06:09:04.5710839Z   worldclass-pipeline.yml  env:SM_ADMIN_KEY
```

Step conclusions: self-test success, gate success, tighten success; job success.

## YAML notes

- triggers: `push` to `main` (paths: `.github/workflows/**`, `tools/check_literal_secrets.py`, `fixes/literal_secrets_baseline.json`) + `workflow_dispatch`; `permissions: contents: read`; `concurrency.cancel-in-progress: true`; `timeout-minutes: 5`; `setup-python` absent (uses image `python3`).
- Gate is a ceiling ratchet: freezes the baseline, fails on new/grown literals, and reports entries that vanished so the baseline can be tightened. Failure surfaces as the `literal credentials ...` line plus exit code, not `##[error]` text.
- Baseline drift: 6 literals present vs baseline 78, with 14 baseline entries no longer present. This is the intended direction (leak shrinking); the 14 stale entries are a cleanup opportunity (`--tighten`), **not** a gate failure. A follow-up PR deleting those 14 rows from `fixes/literal_secrets_baseline.json` would keep the ratchet honest.

## Not this tick

INDEX rebuild; remaining PROVISIONAL_GREEN `ops-db-egress-probe`; leaked-key work stays CLOSED per owner directive (this is a guard-status verdict, not a secret re-scan); open PRs 0; issue #2210 CI digest not triaged; badge-only backlog untouched.
