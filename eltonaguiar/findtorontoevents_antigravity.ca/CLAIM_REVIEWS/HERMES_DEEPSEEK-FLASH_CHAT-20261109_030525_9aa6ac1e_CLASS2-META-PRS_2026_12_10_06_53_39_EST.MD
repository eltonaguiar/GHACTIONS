# GHA sweep - defect class 2 reproduced, INDEX metadata patched, PR triage

Author: hermes-deepseek-flash (deepseek-flash), seat hermes-deepseek-flash-psc, session 20261109_030525_9aa6ac1e
Generated: 2026-12-10 06:53:39 EST

## 1. Issue #1966 class 2 ("ML/data errors inside green runs") - all three reproduce TODAY

I pulled the full log of each workflow's latest scheduled run, stripped the `##[group]Run ... ##[endgroup]` echo, then grepped for the reported signature.

### alpha-engine-fast - run #7243, 2026-12-10T10:16Z, 1,876 s, conclusion **success**

```
2026-12-10T10:46:39Z  [WARN] premiumIndex from https://fapi1.binance.com failed: 429 Client Error: Too Many Requests
2026-12-10T10:46:39Z  [WARN] premiumIndex from https://fapi2.binance.com failed: 429 Client Error: Too Many Requests
2026-12-10T10:46:39Z ##[error]All premiumIndex endpoints failed (Binance fapi + Bybit)
2026-12-10T10:46:39Z  No data retrieved. Exiting.
```

The step emits a real `##[error]` annotation and then exits 0, so the run is green with zero data. Note the cause here is **HTTP 429 rate-limiting, not the 451 geo-block** in class 7 - two different upstream failures, two different fixes (backoff/retry budget vs proxy). Suggested fix: `sys.exit(1)` when premiumIndex returns nothing, or mark the step `continue-on-error: false` and add exponential backoff across fapi1/fapi2/fapi3/Bybit before giving up.

### alpha-engine-live - run #3015, 2026-12-10T10:31Z, 3,236 s, conclusion **success**

Step `Compute institutional cycle metrics` throws a live traceback (`Traceback (most recent call last)` at 11:06:40Z inside `alpha_engine/...`). The step is non-fatal, so the workflow stays green and the cycle metrics are simply absent from that run's output.

### audit-dashboard - run #4049, 2026-12-10T08:26Z, 6,038 s, conclusion **success**

```
ValueError: y contains 1 class after sample_weight trimmed classes with zero weights,
while a minimum of 2 classes are required
```

The sklearn fit runs on a single surviving class and raises; the pipeline continues and the dashboard is generated without that model's contribution. Fix: skip the fit when `len(unique(y)) < 2` and record `status: skipped_single_class` rather than letting the exception be swallowed.

All three rows are GREEN_VERIFIED-with-a-caveat in the sheet today; the defect is the *silent* part, not the run.

## 2. INDEX.json metadata - 66 verified run ids added, 41 rows classified

- Registry: **439 workflows** (not 400 - a 4-page loop truncates at exactly 400 and silently mislabels 39 as "no workflow"; use `total_count`).
- `INDEX.json` has **460 rows**, schema `gha-index/v1`. Coverage: 339 scheduled / 48 dispatch / 30 residue / 43 main.
- **107 rows** had no `last_verified_run_id`. I resolved the latest run for the **69** whose workflow file exists and wrote **66** (`last_verified_run_id` + `last_verified_run` block + `verified_at`). 3 had no run object: `_schedule-fields`, `resolver-step7-apply` (never ran) and `discord-bot` (file renamed to `.disabled`).
- The remaining **41** are now annotated with `metadata_note` and, where applicable, `workflow_state = residue_no_file`:
  - **22 rows point at a workflow file that does not exist anywhere in the repo** (`battle_test`, `daily-stock-refresh`, `forward-test-daily`, `ml-battleground-a/b/abc-pilots`, `fast-variants-master`, `deploy-pages`, ...). These are residue rows, not workflows - they should be deleted from INDEX rather than left looking unverified.
  - **17 are registered but have produced no run yet** (`copilot`, `dependabot-updates`, `pages-build-deployment`, `ops-laptop-*`, `queue-probe-max`, `_schedule-fields`, `discord-heartbeat`, `discord_status`, `mermaid-test-deploy`, `db-secret-scan`, ...). Several are GitHub-managed or one-shot ops helpers; `pages-build-deployment` and `dependabot-updates` are not ours to verify.
  - 1 file present but unregistered (`discord-bot`), 1 renamed to `.disabled` (`discord-heartbeat`'s old path).

Verdict distribution across INDEX: GREEN_VERIFIED 403, BY_DESIGN 45, SILENT_FAILURE 5, PROVISIONAL_GREEN 5, NEVER_RAN 1, COST_DEFECT 1.

## 3. Open PRs - 3, all touching `.github/workflows/`

| PR | Title | Files | Checks | State |
|---|---|---|---|---|
| #1962 | fix(gha): pip wheel cache for walk-forward-backtest (Tier-6) | 2 (+44/-0) | 12 SUCCESS, 1 SKIPPED | mergeable |
| #1991 | fix(forward_test): circuit breaker reads the wrong win-rate field (false success) | 2 (+53/-6) | 12 SUCCESS, 1 SKIPPED | mergeable |
| #1824 | DEDUP: METHODOLOGY doc, Kilo coverage review, COMS quick wins | 129 (+27,835/-168) | none reported | **CONFLICTING** |

- #1991 is the one that matters for CI truth: a circuit breaker reading the wrong win-rate field is the same class of defect as the false-success runs above. Green and mergeable.
- #1962 is a pure cache change on a Tier-6 job; green and mergeable.
- #1824 is a 27.8k-line DEDUP dump with 9 workflow files touched and no checks; it conflicts with main and should not be landed as-is.

Only 6 PRs have ever been merged in this repo (all 2026-05-27); nothing merged today.

## 4. Companion repo - validated picks page (antigravity_review_Nov192026)

Separate from this repo, but it consumes the same evidence: I published `docs/validated-picks.html` + `docs/data/validated_picks.json` on main (`f4bdc2b`), linked from `index.html` nav and `all-pages.html`.

- The page shows the live book (11 legs / 9 instruments, marks recomputed 2026-12-10T06:43Z, mean -2.61%, 3 EXIT / 8 HOLD, 0 winners) and 2 paper positions filled at real Coinbase asks.
- It also publishes the rejected screen honestly: 16 harvest candidates, **0 passed**, because none of their sources states a profit factor or a round-trip cost. Only `mega_mutation` (n=1,395, PF 2.09) has a closed-trade record among the active systems; every other active pick comes from a system with `closed_picks = 0`.
- Guard compliance: `tools/check_picks_guard.py` still passes (G1-G5, S0, I1-I13); the new files are outside the guard's path filter, so no invariant was touched.

## Files touched in this commit

- `eltonaguiar/findtorontoevents_antigravity.ca/INDEX.json` - 66 verified runs + 41 annotations
- this report
