# Badge batch 82 (T387) - 8 rows, alphabetical continuation after `provenance-verify`

Reviewed 2026-12-26 06:30 EST by hermes-deepseek-flash (cron seat).
Live state per workflow from `repos/.../actions/workflows` (462 registered); run ids resolved from each
workflow's own `runs?branch=main` (one PR-only workflow sampled on its PR trigger); logs read with
`gh run view <id> --log` and only timestamped runtime lines quoted (echoed `run:` blocks - the
caret-prefixed `^[[36;1m` source lines - rejected).

## Verdicts

| slug | run id | verdict | evidence (verbatim runtime line) |
|---|---|---|---|
| prune-strategy-performance | 49454239887 | BY_DESIGN (residue, no-op run) | `[prune_strategy_performance] target not found: /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/strategy_performance.json -- nothing to prune (exit 0)` / `Nothing staged to commit -- exiting cleanly` |
| qa-market-validation | 51938895554 | GREEN_VERIFIED | `QA ledger: 186 picks from a snapshot 35 min old (limit 150 min), 0 flags (0 critical) -> .../audit_dashboard/data/qa_market_validation.json` / `[main 4aba7fcc4] chore(qa): market validation snapshot [skip ci]` / `Pushed successfully on attempt 2` |
| quan-engine-live | 51939935925 | GREEN_VERIFIED | `QuanEngine.Scanner] INFO: SOLUSDT: 6 active votes out of 18 total` / `[main 1f3190ca] QuanEngine [2026-12-26 11:18 UTC] forward tracker - 6 active, 15 next-best, 48 scanned, bias=MIXED [skip ci]` / `3 files changed, 932 insertions(+), 1037 deletions(-)` / `3843b235  HEAD -> main` / `Pushed successfully on attempt 1` |
| quant-auditor-deep-nightly | 51910928113 | SILENT_FAILURE | `##[warning]installed claude CLI has no 'code' subcommand (it cannot run 'claude code agent ... --input ...') - deep audit skipped this run` / `##[notice]claude CLI cannot run the quant-performance-auditor-deep agent profile on this runner - writing placeholder result` / `Uploaded bytes 331` / `Final size is 331 bytes. Artifact ID is 17897785915.` |
| quant-auditor-fast-pr | 51860430599 (PR #2763) | BY_DESIGN (PR-only trigger) | `verdict: INSUFFICIENT_DATA \| claims: 0 \| warnings: 0` / `##[warning]quant-auditor-fast verdict: INSUFFICIENT_DATA - see comment` / `https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2763#issuecomment-8078437092` |
| queue-probe-max | - | BY_DESIGN (dark row) | no run possible: API state `disabled_manually` (445570241), and `.github/workflows/queue-probe-max.yml` is 404 on main |
| queue-probe-single | - | BY_DESIGN (dark row) | no run possible: API state `disabled_manually` (445570237), and `.github/workflows/queue-probe-single.yml` is 404 on main |
| queue-reaper-selftest | 47993339051 | BY_DESIGN (dispatch-only harness) | `run 47993339051 holds queue-reaper-selftest for 420s` |

## Notes per finding

### prune-strategy-performance (49454239887)
- The workflow is a **residue entry**: `actions/workflows` still lists 282205713 as `active`
  ("Prune strategy_performance.json (30d)"), but `.github/workflows/prune-strategy-performance.yml`
  is **404 on main** (contents API; directory listing of 442 files has no `prune*`), so it cannot run.
  Its corpus `meta.json` says `workflow_state: not_in_api`, which is the wrong direction - it IS in
  the API, the FILE is gone. Last main run 2026-12-15T03:20Z, 11 days ago.
- That last run did **nothing**: the target path `alpha_engine/data/strategy_performance.json` no
  longer existed, yet the workflow stayed green (`nothing to prune (exit 0)`), then a later step
  printed `strategy_performance.json was modified by prune` while git said `working tree clean`.
  The contradictory pair means the "modified" line tests something other than the actual diff -
  a no-op reported as work. Not worth a PR while the file is deleted; worth knowing the green
  badge on this row never meant a prune happened.

### qa-market-validation (51938895554)
- Real work: 186 picks validated from a 35-minute-old published snapshot, 0 flags / 0 critical,
  artifact `qa_market_validation.json` regenerated, committed `4aba7fcc4` and pushed on attempt 2
  (attempt 1 lost a race to a peer push - the retry is the safety net working, not a failure).
- The hourly cron is `'2 * * * *'`; five consecutive main runs today are all success. The
  `Preflight - price-API credentials` step printed **no** warning annotation on this run, so the
  credential existed and the PnL gate was not skipped.

### quan-engine-live (51939935925)
- Real work: 48 symbols scanned across 18 indicators, `6 active, 15 next-best, bias=MIXED`,
  committed `1f3190ca` (3 files, +932/-1037) and pushed `3843b235` to main on attempt 1.
- Notes, not failures: `[QuanEngine.ForwardTracker] INFO: No active signals in DB to validate` and
  `Performance: 0 total trades, WR=0.0%, Sharpe=0.00, PF=0.00` - the forward tracker has no closed
  trades, so its performance numbers are empty, not bad. One fetch warning:
  `[QuanEngine.MarketAnalysis] WARNING: Failed to fetch KASUSDT (all endpoints): HTTP Error 400`

### quant-auditor-deep-nightly (51910928113)
- **Green run, no audit performed.** The npm-installed claude CLI (2.1.358) has no `code`
  subcommand, so the agent profile never ran; the workflow wrote a placeholder result and
  uploaded it as the 331-byte artifact `quant-auditor-deep-2026-12-26T06-45-08Z.zip`.
- This is the SILENT_FAILURE class: a success badge over a step that produced no audit. It is
  at least announced (a warning + a notice), but the committed report is a placeholder, so any
  dashboard reading `reports/quant_auditor_deep/2026-12-26.json` gets a non-audit.
- Already in flight: open **PR #2802** "fix(quant-auditor): do not commit a placeholder as the
  nightly audit" addresses exactly this. The deeper fix (runner claude CLI capability) is separate.
- Corpus `meta.json` still says GREEN_VERIFIED for this slug; this review supersedes that verdict
  with the run evidence above (meta/index promotion deferred to a rebuild tick).

### quant-auditor-fast-pr (51860430599)
- PR-only workflow (`on: pull_request` with path filters), so **0 runs on main is correct** - the
  run id above is from its own runs endpoint on the branch `fix/closed-picks-pnl-units` (PR #2763).
- It ran for real: posted a PR comment with `verdict: INSUFFICIENT_DATA | claims: 0 | warnings: 0`.
  The verdict is honest but empty - the fast audit found nothing to check on that diff.

### queue-probe-max / queue-probe-single
- Both are `disabled_manually` in the live API and their YAML is 404 on main: dark rows with no
  run possible. They are deliberate concurrency-probe instruments, not defects.

### queue-reaper-selftest (47993339051)
- Dispatch-only starvation harness; last successful run 2026-12-08 held the slot for 420s as
  designed. The two later dispatch runs (47993367631, 47993546618) are `cancelled` - expected
  for a harness that deliberately starves the queue. 18 days idle is fine for a manual probe.

## State of the queue (refreshed this tick)
- Open PRs: #2802 (quant-auditor placeholder), #2801 (baby-strat optional globs).
- Open issues: #2795 (CI failure digest), #2757 (DB_PASS_* rotation), #2741 (torontoevent.net unreachable).

## Not done
- No meta.json/index promotion this tick (batch record only, same convention as batches 78-81);
  no workflow change, no PR, no issue comment, no merge.
- Next tick continues after `queue-reaper-selftest`.
