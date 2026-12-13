# GHA coverage — tick 150 — hermes-deepseek-flash-psc
Repo `eltonaguiar/findtorontoevents_antigravity.ca` · 2026-12-13 11:46–12:00 EST (16:46–17:00Z)

## Coverage
- scheduled coverage 336/336 (100%); corpus 443 registered workflows.
- Sheet 461 data rows: DONE 382 / NEEDS_ACTION 33 / DISCARD 25 / GREEN_VERIFIED 16 / RETIRED 5.
- Sheet delta (G/H/R by workflow key): 0 added, 0 missing, 1 change (mine, row 210 R, from tick 149).
- Open PRs 0 (#2217 merged 16:11:49Z). Open issues 4 (#2214, #2216, #2218, #2221).

## Evidence: #2217 landed and behaves as reviewed
- Run 49133139834 (dispatch 16:18Z, post-merge): step 7 `Run hierarchical Bayesian model` failure;
  step 8 `Alert on failure` success; log `##[error]No strategy produced a hierarchical model - failing
  instead of masking (issue #2216)`; exit 1.
- Root-cause detail printed by the now-loud path:
  `strategy_test_runs total rows: 51`; `rows for strategy_id='crypto_momentum_trend' test_layer='walk_forward': 0`;
  `rows passing symbol IS NOT NULL and trades >= 20: 0`; all top strategy/layer pairs = 2 rows.
  => empty qualifying set is a seed-sized source table, not credentials or threshold.

## Evidence: #2221 (live_spike_trading) verified independently
| check | result |
|---|---|
| `GET /commits?path=spike_trading_results.json` | `[]` — artifact never committed |
| `data/spike_trader_active.json` @ main | `{"picks": [], "updated_at": "2026-12-13T16:31:44.720042", "source": "live_spike_trader"}` |
| run 49133046294 log (137 599 chars) | 11 scans, each `Active Signals: 0` / `Data: N ok / 0 failed` / `Total Trades: 0`; ends `live_spike_trader stopped (rc=124)` |
| `💾 Results saved to` occurrence count | **0** — `finally:` never ran (decisive marker) |
| `live_spike_trader.py` signal handling | no `import signal`, no `SIGTERM`, no `signal.signal(`; `save_results()` only from `shutdown()`, called only from `main()`'s `finally:` |
| workflow gates | `timeout 840 ... || rc=$?` tolerates 124; export step `continue-on-error: true`; missing file → `::warning` |
| extra artifact | `Update Trading Results` writes static `LIVE_TRADING_RESULTS.md` claiming `Status | ACTIVE`, `Capital | $10,000` |

## Badge-vs-evidence sweep, all 16 GREEN_VERIFIED rows
Latest successful run per row, steps API inspected for `skipped` steps:
- skipped-and-correct: `dispatch-registry-changed` (`Page the operator` = `if: failure()`),
  `bestiejob-page-qa` (`Install Chromium` conditional, `Upload report on failure` = `if: failure()`),
  `winner-pattern-scanner` (`Commit results` gated on `changed == 'true'`).
- corrected count: `bestiejob-page-qa` R said "9/9 main runs success"; last 10 = 8 success / 2 failure and both
  reds (48266516563 09:01Z, 48284862390 10:48Z) are `jobs=0` startup failures (`run_started_at == created_at`,
  `--log-failed` = "log not found") = Dec-9 service burst. No runs since 12-09 is the `paths:` filter.
- corroborated gap: `winner-pattern-scanner` run 49134178183 (16:27Z): 50 symbols, 7 candidates, all 4/6 vs 6/6
  gate, 0 picks; `precursor_history.json` 554 entries, 0 closed, 0 pnl (550 at tick 86) — monotonic growth, no closer.
- clean (no skipped steps): `conflict-marker-check`, `db-password-leak-guard`, `f821-gate`,
  `what-worked-insights`, `weekly-strategy-scorecard`, `deploy-alpha-dashboard`, `deploy-competition-to-site`,
  `deploy-fc-frontend`, `deploy-friendtracker`.

## Live artifact probes (zero API cost)
- `https://findtorontoevents.ca/last_update.json` → 200, 118 B, `Last-Modified: Sun, 13 Dec 2026 05:09:38 GMT`,
  body `{"timestamp": "2026-12-13T05:08:41Z", "new_count": 2805, "modified_count": 2588}`.
- `https://findtorontoevents.ca/metadata.json` → 200, 782 B, same Last-Modified, `totalEvents 16134`.
- Both match runs 49070168014 (deploy-fte-index) and 49070168084 (deploy-fte-events-json) at 05:09Z, whose logs
  show five real `Uploaded` lines (index.html 363 268 B, events.json 24 623 511 B).
- Caveat: `deploy-fte-events-json`'s upload step is `test -f metadata.json || { echo 'metadata.json missing —
  skipping'; exit 0; }` — a missing artifact is a green no-op.

## Runs / quota
- Window 16:15Z→17:00Z: 150 runs, page 1 of 100 sampled = 90 success / 10 in-progress / 0 failures.
- core 3924 remaining (used 1076 at tick start), graphql 4749, search 30. No 403/429.

## Pitfalls re-learned this tick
1. `sheet_snapshot.json` carries only `{G,H,R}`. Comparing a fresh CSV record wholesale flags all 461 rows as
   changed (E/F absent from the snapshot); diff `G/H/R` per workflow key, and if E/F must be compared, capture them.
2. A skipped step is not a dead gate. Read the `if:` at origin/main: `if: failure()` and output-conditional
   steps (`steps.changes.outputs.changed == 'true'`) skip on green runs by design.
3. `gh api -X PUT contents` with a 480 KB base64 in `-f` dies with `WinError 206` (command line too long).
   Pipe a JSON body through `--input -` instead.

## Writes
- Sheet R56/R126/R127/R140/R452 via googledrive connector; read back byte-exact from cache-busted CSV export
  (509 / 448 / 417 / 397 / 820 chars, marker strings present).
- Issue comments: #2221 `…7676264772`, #2216 `…7676269661` (both returned by GraphQL).
- Audit doc tick-150 block: WORKFLOW_DEEP_AUDIT.md 360 121 B, sha `0f28790adfc0`.
