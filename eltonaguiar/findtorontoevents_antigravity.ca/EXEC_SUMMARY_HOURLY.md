# Executive summary - full workflow coverage (2026-12-22T00:15Z)

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: full.

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 351 |
| RED | 18 |
| PENDING | 5 |
| SKIPPED | 2 |
| CANCELLED | 8 |
| NO MAIN RUN | 13 |
| NEVER RAN | 2 |
| UNREADABLE | 44 |

End-to-end reviewed: **369 of 443** (green, or non-green with an established cause). Still needing a log read: **74**.

## Changes since the previous check

- first run: this is the baseline

## Fix queue (PR opened, waiting on next run after merge)

- `ops-db-egress-probe-hosted.yml` PR #2534 - latest main run FAILURE (2026-12-21T22:33:44Z)
- `torontoevent-spike-scanner.yml` PR #2535 - latest main run None (-)

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `automated-reporting.yml` owner=unassigned latest=CANCELLED run=50772420241
- `backtest-and-deploy.yml` owner=unassigned latest=FAILURE run=50897358543
- `ci.yml` owner=unassigned latest=IN_PROGRESS run=50933186445
- `claude-gainer-tracker.yml` owner=unassigned latest=FAILURE run=50888721145
- `copy-trader-intelligence.yml` owner=unassigned latest=PENDING run=50919735811
- `cross-aggregator.yml` owner=unassigned latest=PENDING run=50932377706
- `db-password-leak-guard.yml` owner=unassigned latest= run=None
- `db-secret-scan.yml` owner=unassigned latest= run=None
- `deploy-fte-index.yml` owner=unassigned latest=SKIPPED run=50780979849
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `dna_strategy_pipeline.yml` owner=7740 latest=FAILURE run=50895444104
- `genome-daily-pipeline.yml` owner=unassigned latest=CANCELLED run=50900054470
- `gha-scan-job.yml` owner=unassigned latest= run=None
- `masking-policy-lint.yml` owner=unassigned latest= run=None
- `mermaid-test-deploy.yml` owner=unassigned latest= run=None
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=50930206968
- `ops-arm64-fleet-validation.yml` owner=unassigned latest= run=None
- `ops-laptop-ssh-setup.yml` owner=unassigned latest= run=None
- `ops-laptop-ssh-tunnel.yml` owner=unassigned latest= run=None
- `ops-laptop-wsl-addkey.yml` owner=unassigned latest= run=None
- `ops-laptop-wsl-probe.yml` owner=unassigned latest= run=None
- `penny-stock-picks.yml` owner=unassigned latest=CANCELLED run=50799117762
- `protected-path-guard.yml` owner=unassigned latest=PENDING run=50932888202

## Workflow class with an unresolved mechanism (needs runner access)

- 6 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml, fetch-movies-v3.yml, forex-smart-picks.yml, kimi-feb172026-live.yml, torontoevent-rapid-validation.yml, traditional-test-portfolios.yml

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
