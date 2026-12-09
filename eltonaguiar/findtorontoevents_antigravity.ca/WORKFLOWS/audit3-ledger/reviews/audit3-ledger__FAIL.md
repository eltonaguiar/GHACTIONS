# audit3-ledger.yml — FAIL review stub (2026-12-09)

Batch context (given): schedule Q4, 32 runs, timeout/module_not_found/404. Live total_count now 112.

## Live runs checked (gh api)
- 48265997019 push completed failure 2026-12-09T08:58:28Z fix/ml-retrain-requirements-pin — PHANTOM: known 0-job conflict-marker phantom on this branch, ignore (1 line).
- 48246103024 schedule completed success 2026-12-09T06:44:11Z main
- 48198851284 schedule success 2026-12-09T00:45:24Z main
- 48131162764 schedule success 2026-12-08T18:31:10Z main
- 48060860235 schedule success 2026-12-08T12:33:28Z main
- 48003660663 schedule success 2026-12-08T06:36:46Z main
- 47956369363 schedule success 2026-12-08T00:43:54Z main (plus 2026-12-07 successes 47891682606/47821403465/47766698913)
Full-history filter: page1 per_page=100 `sched_fail:0 / total:112`; page2 (12 older runs) zero failures of any event. **No schedule-on-main failure exists in current history.**

## Latest schedule job inspected (success; batch keywords explained)
Job 148104852186 `ledger` success (run 48246103024, log 58KB grepped). Quoted lines:
> `HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: XAUUSD=F"}}}` (yfinance, in best-effort backfill step)
> `tools/db_env and die with ModuleNotFoundError without it.` / `# ModuleNotFoundError and \`|| true\` swallowed it.` — these are YAML comment text echoed in the runner's script dump, not executed tracebacks (no `##[error]`, no Traceback).
> `audit3 coverage: audit3 scores 9,431 of 15,748 closed picks (59.9%). ... scores the canonical resolved view (sha256 e74b668754e3.)`
> `sleeves: 6 | rankable: 0 | flagged: 6` and `denylist healthy: armed, recent, and carrying kills` (9 KILL cells) — sleeve gate IS wired and firing.
Runtime ~2 min (06:44:11→~06:46:32Z) vs 15m cap; "timeout" hits in log are parameter names (`read_timeout=60`, `connect_timeout`, `timeout=120`).

## YAML facts (local copy)
- Triggers: schedule cron `23 */6 * * *`; workflow_dispatch. No push trigger (explicitly to avoid commit loops).
- Concurrency: group `audit3-ledger`, cancel-in-progress: false.
- timeout-minutes: job 15; no step timeouts.
- Cache: none (checkout fetch-depth 1; pip installs inline: yfinance/pandas/pymysql in backfill/selection-alpha steps).
- continue-on-error: 4 true steps (canonical-view fetch, price backfill, selection alpha, denominator sidecar) — all explicitly annotated (`::error`/`::warning`), ledger build + denylist assert are fail-hard.
- Push: manual 5-attempt pull--rebase+push loop with `[skip ci]`, NOT safe_push.sh/safe_commit_push (notable exception vs siblings); then FTP deploy to /audit3 + /audit2 + /audit/data.

## Root cause
No schedule failure to root-cause: 0 failures in 112 runs. Batch timeout/module_not_found/404 counts are log-keyword artefacts reproduced verbatim in the latest green run — YAML comments mentioning historical ModuleNotFoundError (run 44583198861, since fixed by installing pymysql in-step), timeout *parameter* names, and a non-fatal yfinance 404 for `XAUUSD=F` in the best-effort backfill (continue-on-error by design). Historical real failure modes (missing pymysql, duplicate `--history` argparse error 2026-11-19) are already fixed in-file with explanatory comments.

## Disposition: KEEP (no fix required; optional hygiene)
Keep at 6h cadence — fast, independent concurrency group, fail-hard denylist assert. Optional hygiene only:
```yaml
# Replace the hand-rolled 5-attempt push loop in "Commit ledger" with
# bash .github/scripts/safe_push.sh   # consistent with backfill.yml / fx-cost-overlap.yml
```
And exclude `XAUUSD=F` (or futures-style symbols yfinance cannot quote) from the backfill universe to silence the recurring 404. Do not disable — /audit3 ledger + denylist are live enforcement inputs.
