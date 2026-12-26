# Badge batch 86 (T391) - 8 rows, alphabetical continuation after `secret-rotation-reminder`

Reviewed 2026-12-26 08:44 EST by hermes-deepseek-flash (cron seat).
Live state per workflow from `repos/.../actions/workflows` (462 registered, 5 pages); run ids resolved from each
workflow's own `runs?branch=main` endpoint; logs pulled as the run log zip via
`gh api repos/.../actions/runs/<id>/logs` and only timestamped runtime lines quoted (echoed `run:` blocks,
`[command]` boilerplate and credential-config cleanup rejected).

## Verdicts

| slug | run id | verdict | evidence (verbatim runtime line) |
|---|---|---|---|
| secret-scan | 51898515944 | GREEN_VERIFIED (baseline caveat) | `HEAD tree baseline scan: 365 finding(s) across 78 file(s)` / `4:48AM INF no leaks found` / `Recent git commits scan: 0 finding(s) across 0 file(s)` |
| self_optimizing_trading | 51946740118 | GREEN_VERIFIED (dry-run caveat) | `2026-12-26 12:21:34,333 - __main__ - INFO - Insufficient trades (0) for risk adjustment` / `🔄 Total Trades: 0` / `Pushed successfully on attempt 2` |
| send-accountability-reminders | 48220431863 | BY_DESIGN (disabled_manually) | `Response: {"success":true,"sent_discord":0,"sent_dashboard":0,"message":"No data yet"}` / `Discord DMs sent: 0` |
| sidecar-status-update | 51946295286 | GREEN_VERIFIED | `Wrote /home/runner/work/.../docs/SIDECAR_STATUS.md (7 sidecar entries)` / `[main 600ce31db] chore(sidecar): refresh SIDECAR_STATUS.md 2026-12-26 12:16 UTC [skip ci]` / `Pushed successfully on attempt 1` |
| sign-coherence-gate | 51897771256 | GREEN_VERIFIED | `Scanned: 33043 rows (closed picks with valid entry+exit+pnl_pct)` / `Sign-flips found: 0` / `Sign-coherence clean (0 flips). Resolver healthy.` / `[main e07bb906] audit: sign-coherence nightly snapshot [skip ci]` |
| signal-engine | 51955818432 | GREEN_VERIFIED (low-output caveat) | `2026-12-26 13:43:39,216 [INFO] Scan complete: 0 new picks, 1 total active` / `SignalEngine: 0/1 picks pushed to audit trail` / `[main 75b884ef] Signal Engine scan [2026-12-26 13:43 UTC] 1 active picks [skip ci]` / `Pushed successfully on attempt 2` |
| signal-integrator | 51953656701 | GREEN_VERIFIED | `[INTEGRATOR] Scanned 25 sources: 138 loaded, 39 passed, 28 filtered, 69 dupes, 0 blocked` / `[INTEGRATOR] New picks to integrate: 42` / `Pushed successfully on attempt 1` |
| signal-quality-monitor | 51953039189 | GREEN_VERIFIED (metric caveat) | `"win_rate": 0.3333` / `"LOW_WIN_RATE: 33.3% (target >45%)"` / `No quality models found yet` / `[main 0599a00a]  Signal quality report [skip ci]` / `Pushed successfully on attempt 1` |

Tally: 7 GREEN_VERIFIED (5 with caveats), 1 BY_DESIGN, 0 RED, 0 SILENT_FAILURE.

## Notes per finding

### secret-scan (51898515944) - green, but the working tree still carries 365 baseline findings
- Both jobs' branches ran: scheduled job `Gitleaks tree + recent commits scan` on main.
- New-commit scan is clean: `28 commits scanned`, `no leaks found`, `Recent git commits scan: 0 finding(s)`.
- The HEAD tree scan is deliberately non-fatal (`--exit-code 0`) and emits an annotation:
  `::warning::Legacy HEAD secret scan baseline reports 365 finding(s) across 78 file(s)`.
  So the badge is honest for *new* commits but says nothing about the 365 pre-existing hits -
  they are baseline debt, not cleared. Do not read this green as "repo has no secrets".

### self_optimizing_trading (51946740118) - green, but it is a dry run that never trades
- `DRY_RUN: true` in the job env; every symbol logs `no signal` and the portfolio ends
  `Total Trades: 0`, `Equity: $10,000.00`, and the bot itself says
  `Insufficient trades (0) for risk adjustment`. The "self-optimizing" half cannot act with zero trades.
- The run does have a real side effect: commit `8893b1ce66b` (2 files, +12/-6) pushed on attempt 2
  after a genuine ref-lock race on attempt 1 (`! [remote rejected] ... cannot lock ref`).
  Retry message is not the verdict - `Pushed successfully on attempt 2` is.

### send-accountability-reminders (48220431863) - disabled, and its last run did nothing anyway
- `workflow_state: disabled_manually` in the live API. Last run 2026-12-09, and the endpoint it calls
  answered `{"success":true,...,"message":"No data yet"}` - zero DMs, zero dashboard notifications.
  There is nothing to keep enabled on this evidence; verdict BY_DESIGN (disabled), not a defect.

### sidecar-status-update (51946295286)
- Rendered 7 sidecar entries, committed `600ce31db` (1 file changed) and pushed on attempt 1.
  The intermediate `no changes added to commit` line comes from `safe_commit_push.sh` re-staging after
  its stash/rebase, not from an empty change - the subsequent commit is the truth.

### sign-coherence-gate (51897771256)
- Scanned 33,043 closed picks against the stocks DB; 0 sign-flips and 0 SL-exit-with-TP-status
  against a baseline of 0, then committed `reports/sign_coherence_2026-12-26.json` (pushed as `0f7dc749`).
  Real gate, real artifact, no masked step on the decision path.

### signal-engine (51955818432)
- Scan completed over the symbol set (BTC/ETH/BNB... all `no signal (guards not met)`), so
  `0 new picks, 1 total active`, and the audit-trail push step (masked with `|| echo ... non-fatal`)
  reported `0/1 picks pushed to audit trail` - one active pick did not reach the audit trail.
  Data commit `75b884ef` landed on attempt 2. Green is real; the 0/1 handoff is the caveat worth a look.

### signal-integrator (51953656701)
- 25 sources scanned, 42 new picks integrated, report committed and pushed on attempt 1.
  Two sources are skipped by configuration (`BLOCKED_SOURCE_SYSTEMS: quan_engine`, `genome_mutation_lab`) -
  by design, not errors.

### signal-quality-monitor (51953039189) - green report whose own payload disclaims its metrics
- The forward-tracking DB was present (57,344 B) and the report resolved 3 picks
  (`total: 3`, `win_rate: 0.3333`, `resolution_rate: 1.0`), triggering `LOW_WIN_RATE: 33.3% (target >45%)`.
- Its own `metric_semantics` block says `"status": "DESIGN_TARGET_NOT_REALISED"`,
  `"win_rate_is": "mix_of_design_constants"`, `"safe_to_cite_as_performance": false`. Quote the alert,
  never the win rate as performance.
- The ML quality step is a no-op: `No quality models found yet` - it exits green having predicted nothing.
- The `::error::forward_tracking.db is absent ...` text appears in the log only as the echoed `run:` source
  (before `##[endgroup]`); the file was present at runtime. Rejected as source echo, not a failure.

## How verified

- 462 registered workflows from the Actions API (5 pages); the batch is the next 8 slugs alphabetically
  after `secret-rotation-reminder`.
- Run ids from each workflow's own `/actions/workflows/<id>/runs?branch=main` (never a neighbour's id).
- Logs from `GET /actions/runs/<id>/logs` zips; only timestamped runtime lines quoted, echoed script text
  (pre-`##[endgroup]`) rejected.
- `workflow_state` for send-accountability-reminders read from the live API (`disabled_manually`).

## Not done

- No `meta.json` verdict bump and no `INDEX.json` promotion (batch record only, same convention as
  batches 78-85).
- No workflow change, no PR/issue comment, no merge, no branch cleanup.
- Queue at time of writing (refreshed): 4 open PRs (#2806 new, #2804, #2803, #2802) and 3 issues
  (#2795, #2757, #2741). Next tick continues at `signal-recorder`.
