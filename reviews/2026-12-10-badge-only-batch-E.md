# Badge-only greens, batch E — adjudicated from the run logs (2026-12-10 18:40 EST)

Eight scheduled workflows the fleet snapshot carries as GREEN with no log evidence. Every row below was
adjudicated by resolving the run id from that workflow's OWN `actions/workflows/<file>/runs` endpoint
(`branch=main`), then reading `gh run view --log` and quoting a timestamped runtime line. Source echoed
into the log (`print(`, `def `, `f"`, leading `#`, `sys.exit(`) was rejected, not quoted.

| workflow | run id | event | VERIFIED verdict | deciding runtime line |
|---|---|---|---|---|
| `auto-retire-daily` | 48513088374 | schedule | **VACUOUS_NOOP** | `AUTO_RETIRE_APPLY=0 (DRY-RUN)` / `Strategies evaluated: 0` / `OK: no strategies need quarantine` |
| `ab_analysis` | 48479548382 | schedule | GREEN_VERIFIED | `OK A/B summary -> .../ml_gatekeeper/data/ab_summary.json` then `[main c3d66be9] chore: A/B analysis + zero-PnL audit refresh [skip ci]` then `Pushed successfully on attempt 1` |
| `academic-strategies-daily` | 48555266418 | schedule | GREEN_VERIFIED (degraded data) | `Total: 37 picks` / `56440 alpha_engine/data/priority_picks.json` / `[main 0fc7e825] feat(academic): daily emit + merge into active_picks.json [skip ci]` / `Pushed successfully on attempt 1` |
| `actions-failure-guardian` | 48672124992 | schedule | GREEN_VERIFIED | `"unresolved_failures_count": 1` then `[main 7ab8fd61] Update actions failure guardian status [skip ci]` then `Pushed successfully on attempt 2` |
| `adaptive-trust-tuner` | 48546038703 | schedule | GREEN_VERIFIED | `Written to: .../alpha_engine/data/trust_adjustments.json` / `Last updated: 2026-12-10T12:29:44.743106+00:00` then `[main 3953ec56] Trust tuner update [skip ci]` then `Pushed successfully on attempt 1` |
| `ai-leaderboard-freshness` | 48475454988 | schedule | GREEN_VERIFIED | `[ma_v2] wrote ma_strategy_leaderboard.json, ma_strategy_signals.json, +1 ma_strategy_forward_log.jsonl line` / `7 uploaded, 0 failed, 0 skipped (local missing)` / `Pushed successfully on attempt 1` |
| `audit3-health` | 48604583627 | schedule | GREEN_VERIFIED | `denylist healthy: armed, recent, and carrying kills` / `ledger age 4.8h (generated_at 2026-12-10T12:41:58.421592+00:00)` / `forward rows=488` / `denial rows: 4102 (first 2026-11-19T21:04:52Z, last 2026-12-10T17:12:05Z)` |
| `backup-verify` | 45782858761 | workflow_dispatch (2026-11-26) | GREEN_VERIFIED (run) + SCHEDULE_NEVER_FIRED | `[backup-verify] All checks PASSED.` / `Backup Restore Verification: PASSED` |

## 1. `auto-retire-daily` is the one real defect: a green badge that evaluates nothing

The workflow runs `python alpha_engine/auto_retire.py`, which loads strategy metrics from
`audit_dashboard/data/dashboard_data.json`. That file is gitignored, so a fresh `actions/checkout`
never contains it — and unlike `backup-verify.yml:61-71` and `claudes-test-portfolios.yml`, this
workflow never fetches it. `load_strategy_performance()` therefore returns `{}` and the script prints
`Strategies evaluated: 0` followed by the reassuring `OK: no strategies need quarantine`, then exits 0.

Measured against the real payload (`https://findtorontoevents.ca/audit/data/dashboard_data.json`,
21,300,745 B, `generated_at 2026-12-10T21:06:27Z`, 134 systems), running the script's own
`evaluate_strategy()` unmodified:

* 12 systems have `resolved_picks >= 50` and are therefore eligible for evaluation
* **6 would be quarantined** (after excluding the 6 already in `alpha_engine/quarantine_manifest.json`):
  `crypto_signal_engine` WR 13.6% < 35% after 88 trades · `crypto_winners` PF 0.08 < 0.5 after 50 ·
  `luxalgo_filters` Max DD 541.3% > 20% · `mega_mutation` Max DD 24.3% > 20% ·
  `ml_bg_system_f` Max DD 646.6% > 20% · `super_signals` PF 0.45 < 0.5 after 109
* 4 more hit a rule but are correctly held by the FOREX mutate-before-kill gate
  (`alpha_engine`, `kimi_riseoftheclaw`, `signal_validation`, `stocks_competition`)

So the daily gate reports "nothing to do" while six strategies cross its own hard-kill thresholds.
Caveat on the DD rows: three of the six are driven by `max_drawdown` values above 100% (541%, 646%),
which is a data-shape question separate from this defect — the WR/PF rows (`crypto_signal_engine`,
`crypto_winners`, `super_signals`) do not depend on it.

Same failure shape as the `deploy-riseoftheclaw` gate: a `status=success` run whose gate never ran.
Fix candidate (next tick's PR): fetch the published payload before the run, and make `0 strategies
evaluated` a hard exit 1 instead of a pass.

## 2. `backup-verify` has never had a schedule run — already documented, decision date 2026-12-15

`runs?event=schedule` returns `total_count: 0`; all 7 runs are `workflow_dispatch`, the newest
2026-11-26. The workflow file itself records this (`# NOTE (2026-12-09): GitHub recorded 0
schedule-event runs ... merging a change to this file should re-register the workflow schedule`).
The run cited above passed its own checks, so the run is real; only the trigger is unproven. Next
cron occurrence is the 15th — this is a check to repeat on 2026-12-15, not a new finding.

## 3. `academic-strategies-daily` passed with a documented data degradation

40 `451 Client Error` responses from `api.binance.com/api/v3/klines` (geo-block, not an auth fault)
during the run, yet 37 picks were emitted and committed. The crypto rows in that output therefore
rest on whatever non-Binance path the emit used; the pick count and push are real, the crypto prices
are unverified here. Recorded as degraded, not failed.

## 4. Rule confirmed by this batch: the short SHA in a workflow log is not the pushed SHA

`ab_analysis`, `academic-strategies-daily`, `adaptive-trust-tuner` and `actions-failure-guardian`
each print a local `[main <sha>]` line, then rebase onto `origin/main` and push. The local SHAs
(`c3d66be9`, `0fc7e825`, `3953ec56`, `7ab8fd61`) do not resolve on the remote (HTTP 422), and a
`gh api repos/.../commits/<short>` lookup cannot confirm a push. All four products were confirmed
instead by message, paginating `commits?sha=main&since=2026-12-10T00:00Z`:
`chore: A/B analysis + zero-PnL audit refresh` → `657c50b9` 12:24:36Z ·
`feat(academic): daily emit + merge into active_picks.json` → `d011251f` 13:26:35Z ·
`Trust tuner update [skip ci]` → `41f07619` 12:29:49Z ·
`Update actions failure guardian status [skip ci]` → `f21eaf98` 23:28:37Z.
Verdicts must be anchored on the pushed commit, not the logged one.
