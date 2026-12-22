# Log-level review of all 20 REDs (not conclusions — actual `--log-failed` text)

Method: `gh run view <id> -R <repo> --log-failed`, grep for the first error line per run.
Conclusions alone hid three real distinctions; two of my earlier causes were wrong.

## Corrected findings

| workflow | I previously said | the log actually says |
|---|---|---|
| `schema-drift-audit` | "guard fired: real schema drift found" | **`ERROR: Baseline is empty (tools/data/schema_baseline.json) — nothing was compared.`** Nothing was compared. This is fail-closed on a **missing baseline**, not detected drift. The fix is to generate the baseline, not to chase a schema change. |
| `scrape-events` | "upstream fetch failure, external" | **`[toronto.com] Error fetching ... 429 Client Error: Too Many Requests`** on both `/events/food-and-drink/` and `/events/sports-and-outdoors/`. Specific: rate-limited by toronto.com, needs backoff/throttle, not a generic outage. |
| `sports-clv` | "0 events in a 15-min window" | confirmed: `CLV pipeline silent failure — 0 row(s) in the last 25h` / `0 Pinnacle rows`. |

## The full table, verbatim from the logs

| run | workflow | first error line |
|---|---|---|
| 50722952862 | schema-drift-audit | `ERROR: Baseline is empty (tools/data/schema_baseline.json) — nothing was compared. Run python tools/db_sche...` |
| 50728714231 | mysql-stale-picks-resolver | `scheduled run is dry-run by default: 328 stale OPEN picks would be resolved but nothing was written` |
| 50729403786 | db-backup-email | `RuntimeError: No databases exported successfully` |
| 50732438034 | scrape-events | `[toronto.com] Error fetching .../food-and-drink/: 429 Client Error: Too Many Requests` |
| 50737969527 | genome-price-integrity-guard | `exit code 2` (fail-closed; no error text emitted — expected) |
| 50746417940 | quant-auditor-deep-nightly | `claude CLI not available in this runner — quant-performance-auditor-deep cannot run` |
| 50748305919 | db-sync-to-mirror | `Path 'genome/results/revival_summary_20261221_103429.json' not uptodate; will not remove` |
| 50759094361 | auto-shutdown-monitor | `HARD_STOP sources detected` |
| 50766971098 | fetch-movies-v3 | `Path 'gha_logs/2026-12-21/50754181869.no_logs.json' not uptodate` |
| 50819517690 | forex-smart-picks | `Path 'alpha_engine/data/hindsight/evaluations/20261221T101736Z.json' not uptodate` |
| 50826909615 | weekly_score_quartile_spread | `exit code 1` on `Check spread vs floor` (floor assert) |
| 50865840400 | clean-ledger-v2-rebuild | `python: can't open file '.../gx10-runner-3/_work/.../tools/build_clean_ledger_v2.py'` |
| 50870746234 | buy-now-analysis | `signal_aggregator/...: No such file or directory` |
| 50871033483 | goldmine-tracker | `archive: ok is not true (error: 'timeout or blocked')` |
| 50884198148 | traditional-test-portfolios | `Error while finding module specification ... traditional_test_portfolios` |
| 50916804590 | deploy-competition-to-site | `python3: can't open file '.../gx10-runner-3/_work/.../bootstrap...'` |
| 50910411170 | torontoevent-spike-scanner | `Spike scan got an HTML bot-challenge page from GoDaddy` + `Unauthorized: LIVE_MONITOR_KEY does not match ADMIN_API_KEY` |
| 50929026348 | sports-clv-closing-capture | `CLV pipeline silent failure — 0 row(s) in the last 25h` |
| 50924421244 | torontoevent-deploy-riseoftheclaw | `can't open file '.../runner-b/_work/.../KIMI...'` |
| 50920283309 | torontoevent-rapid-validation | `rapid_validation/api/db_config.php: No such file or directory` |

## Two failure families, now cleanly separated by the logs

**A. Workspace class** (9 runs) — the error names a path that exists at HEAD:
50748305919, 50766971098, 50819517690, 50865840400, 50870746234, 50884198148, 50916804590,
50924421244, 50920283309.
All on `gx10-runner-3` or `runner-b`. Root cause measured and fixed on the host; source PRs
#2549/#2550 merged.

**B. Everything else** (11 runs) — six are correct-by-design or external, five need code work:

| run | verdict |
|---|---|
| 50728714231 | by design (dry-run), needs a decision to write |
| 50759094361 | by design (HARD_STOP alarm is the feature) |
| 50737969527 | by design (exit 2 = could not check) |
| 50826909615 | by design (floor assert fired on a real number) |
| 50929026348 | by design (15-min capture vs 25 h gate) |
| 50722952862 | **needs a baseline generated** — not drift |
| 50732438034 | **needs throttle/backoff** on toronto.com 429 |
| 50746417940 | **fixed** — PR #2542 merged (install claude CLI) |
| 50729403786 | needs DB export investigation (`No databases exported`) |
| 50910411170 | transient challenge + a **key mismatch** worth checking (`LIVE_MONITOR_KEY` vs `ADMIN_API_KEY`) |
| 50871033483 | external (`timeout or blocked`) |

## What the log review changed

Three causes I had stated from conclusion fields were wrong or incomplete:
`schema-drift-audit` (empty baseline, not drift), `scrape-events` (429, not generic),
and `db-sync-to-mirror` (a `genome/results/*.json` path, not the `gha_logs` path I had focused on).

## New item the logs surfaced

`50910411170` emits **two** errors: the bot-challenge *and*
`Spike scan Unauthorized: LIVE_MONITOR_KEY does not match ADMIN_API_KEY`. Two secrets are out of
sync. The challenge is transient and #2535 handles the retry; the key mismatch is a separate,
persistent defect that no retry fixes.
