# 2026-12-21 runner census of the 18 failures

Every failure from the latest-run census, grouped by the runner that executed it. This is the
view that turns 18 apparently unrelated defects into two mechanisms.

## On gx10 (7) — all one reused-workspace class, four symptoms

| workflow | runner | symptom | PR |
|---|---|---|---|
| `db-sync-to-mirror` | gx10-arm64-linux-3 | `Path '…' not uptodate; will not remove from working tree` | #2541 |
| `clean-ledger-v2-rebuild` | gx10-arm64-linux-3 | doubled `PYTHONPATH`, present script "not found" | #2543 |
| `buy-now-analysis` | gx10-arm64-linux-3 | `buy_now_report.txt: No such file or directory` (dir exists in repo) | #2544 |
| `traditional-test-portfolios` | gx10-arm64-linux-3 | `Error while finding module specification for 'alpha_engine.traditional_test_portfolios'` (46,174-byte module exists) | open |
| `forex-smart-picks` | gx10-arm64-linux-2 | same `not uptodate` error as db-sync | open |
| `mysql-stale-picks-resolver` | gx10-arm64-linux | dry-run by design — **not a defect** | none |
| `goldmine-tracker` | gx10-arm64-linux | `archive: ok is not true (error: 'timeout or blocked')` — upstream | none |

## On GitHub-hosted (11) — nothing to do with the workspace

| workflow | cause |
|---|---|
| `schema-drift-audit` | exit 1 is **correct**; the guard reports real drift in `ejaguiar1_stocks` |
| `db-backup-email` | empty password secret — `using password: NO` |
| `genome-price-integrity-guard` | Binance **HTTP 451** on every endpoint (geo-block) |
| `quant-auditor-deep-nightly` | image stopped shipping the `claude` CLI (PR #2542) |
| `auto-shutdown-monitor` | `HARD_STOP` guard firing on a real condition |
| `weekly_score_quartile_spread` | real `|spearman| 0.09854 < 0.10000` floor, plus `no DB password found` |
| `torontoevent-spike-scanner` | transient GoDaddy challenge (PR #2535) |
| `sports-clv-closing-capture` | `0 events_in_window` — deprioritised by owner |
| `fetch-movies-v3` | **NOT RESOLVED** — ran on gx10-arm64-linux-2, failure line not exposed |

## Why one workspace produces four symptoms

A half-materialised tree with stale `skip-worktree` bits fails differently depending on what the
job touches first: `actions/checkout` aborts on a path it must remove, a doubled `PYTHONPATH`
makes a present file unresolvable, a redirect target's directory is absent, or a module import
finds no spec. A per-workflow bug hunt therefore keeps finding 'unrelated' defects that are one
defect wearing four masks.

## Evidence that runner `-3`, not the code, is the poisoned one

| workflow | green | red |
|---|---|---|
| clean-ledger | 12:11 on **-3** | 18:09 on **-3** |
| buy-now | 12:38 on -2 | 18:34 on **-3** |
| forex-smart | 12:18 | 14:13 |
| traditional | 13:45 | 19:47 on **-3** |

The two same-runner pairs rule out a routing change: the label was `gx10` both times.

## The open design question

#2541, #2543 and #2544 each add the same inline pre-checkout clear, because each touches a
different workflow file. The alternative is one repair: reset the `-3` workspace, or run
`.github/actions/recover-workspace` before checkout on every gx10 job. Per-workflow is additive
and cannot break a hosted runner (the step no-ops without `.git`), but it is three copies of one
idea and belongs consolidated once the owner picks a direction.