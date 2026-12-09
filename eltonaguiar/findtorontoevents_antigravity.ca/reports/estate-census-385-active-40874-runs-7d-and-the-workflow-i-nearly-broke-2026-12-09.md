# Estate census: 385 active workflows, 40,874 runs in 7 days — and a workflow I nearly broke — 2026-12-09 (wakeup 83)

Four parallel shards pulled per-workflow `total_count` for the 7 days to 2026-12-09. Three shards' data survived
their own reporting (one lost its file to a schema clobber, re-pulled by hand), giving **385/385 records, 0 errors**.

## The estate
| | |
|---|---|
| active workflows | **385** |
| runs in 7 days | **40,874** (~5,839/day) |
| 0 runs | 21 |
| 1-3 runs | 35 |
| 4-20 runs | 122 |
| 21-50 runs | 60 |
| **>50 runs** | **147** |

Latest-run event mix: `schedule` 298, `push` 26, `pull_request` 17, `workflow_dispatch` 15, `workflow_run` 5,
`dynamic` 3, none 21.

### Top 15
| runs/7d | event | workflow |
|---|---|---|
| 1,166 | pull_request | `no-stale-db-passwords` |
| 1,112 | schedule | `meme-scanner-v2` |
| 1,071 | push | `workflow-lint` |
| 1,005 | pull_request | `protected-path-guard` |
| 967 | workflow_run | `deploy-competition-to-site` |
| 949 | push | `ci-tests` |
| 945 | push | `ci` |
| 800 | pull_request | `conflict-marker-check` |
| 770 | pull_request | `tribunal-runtime-gate` |
| 747 | pull_request | `secret-scan` |
| 663 | pull_request | `db-password-leak-guard` |
| 657 | schedule | `realtime-challenge` |
| 649 | schedule | `tv-paper-tpsl-watchdog` |
| 616 | schedule | `torontoevent-deploy-riseoftheclaw` |
| 609 | pull_request | `panel-filename-guard` |

**`no-stale-db-passwords` still tops the list at 1,166** even though its PR trigger was path-filtered to
`**/*.py` at `0b768be2` — because this 7-day window is almost entirely pre-fix. The number to watch is next
week's, not this one. Same caveat for `protected-path-guard` (1,005): its PR side is unfiltered *by design*.

## The workflow I almost "optimized" into breaking
`meme-scanner-v2` looked like the obvious target: **three crons on one file**, measured 1,112 runs in 7 days.
The three schedules are not redundant:

| cron | fires/day | step it drives (`if: github.event.schedule == ...`) |
|---|---|---|
| `6-59/10 * * * *` | 144 | Scan meme coins |
| `29 * * * *` | 24 | Deploy PHP + Health Check |
| `28 */3 * * *` | 8 | Resolve past signals + Record daily snapshot |

Removing the hourly and 3-hourly entries would have deleted the PHP deploy, the health check and the signal
resolver — about 32 fires/day of real work, silently. Every fire still pays `Checkout code` + `Set up Python`,
so ~176 startups/day carry three different jobs. The only honest lever here is the 144/day scan cadence, and
that is a product decision about meme-coin reaction time, not a CI cleanup.

## What this changes in the earlier reports
- The "20 active workflows unswept" arithmetic figure is superseded: the path join gives **35 real files**
  unswept (4 more are `dynamic/` GitHub-managed), of which 12 idle and 23 running.
- The estate is **385 active / 49 disabled / 434 total**, versus the page's 400/15 and `INDEX.json`'s 405/14+23.
