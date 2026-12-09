# Where the output actually goes: 15 defect rows, 6 chains written

**2026-12-10T01:05Z.** The output-chain self-test had been failing on `main` because the rule it guards was not met by
the data it guards: `audit-dashboard`, `crypto-intraday-sim`, `hc-parity`, `ml-battleground-retrain`, `obi-snapshot`,
`torontoevent-deploy-riseoftheclaw` and `sign-coherence-gate` carried RED / COST_DEFECT verdicts and recorded no
`output_chain`. Each chain below was derived from the workflow's own stored YAML plus `git ls-tree`/`git grep` against
`findtorontoevents_antigravity.ca@main` - not from memory and not from the run badge.

| workflow | writes | on main | readers | state |
|---|---|---|---|---|
| `audit-dashboard` | `audit_dashboard/data/dashboard_data.json` | **no** | 159 | `uncommitted` |
| `crypto-intraday-sim` | `verified_strategies/paper_pilot/crypto_intraday_sim_state.json` (3,144 B) | yes | 0 | `none` |
| `hc-parity` | `tools/data/hc_parity_baseline.json` (129 B) | yes | 1 | `none` |
| `ml-battleground-retrain` | `ml_battleground/retrain_summary.json` (153 B) | yes | 0 | `orphaned` |
| `obi-snapshot` | `ml_crypto_predictor/enhanced_models/data/orderbook_cache/` | yes | 0 | `orphaned` |
| `torontoevent-deploy-riseoftheclaw` | deployed pages on two web roots | n/a | 0 | `uncommitted` |
| `sign-coherence-gate` | `reports/sign_coherence_<date>.json` (75 on main) | yes | 19 | `none` |

## The three findings worth reading

**`audit-dashboard`'s payload is not in git.** 159 code files read `audit_dashboard/data/dashboard_data.json`, and
`git ls-tree origin/main` has no such file: the 29 MB payload is built in-run and FTP-uploaded straight to `/audit` on
three hosts. Its reachability *is* the deploy - which is why a deploy step that can be skipped on a wall-clock budget is
the whole failure mode, and why the freshness check exists.

**Two committed outputs have no readers.** `ml-battleground-retrain` commits a 153-byte summary beside its retrained
models, and `obi-snapshot` commits an order-book cache; no tracked code reads either path. The models and the cache are
the outputs; the files are run logs pretending to be artifacts.

**`sign-coherence-gate` is the healthy case, and it looked unhealthy.** Its name matched nothing by simple grep, but
there are **75 dated snapshots on main and 19 files that read them** - so its chain is complete. Checking before writing
`orphaned` is what separated it from the two above.

## Why this mattered

The gate was right and the corpus was wrong: a rule requiring defect rows to say where their output goes had been failing
its own self-test for as long as those rows existed, because nobody filled the field. That is the fourth variant of the
same disease measured today - a gate whose *data* makes it permanently red, so its red carries no information.

## Addendum 2026-12-10T01:20Z - the fourth verdict token was outside the rule

The gate reported *"output chain recorded for all 15 ... rows"* while the corpus held **19** defect rows. `MASKED` was
missing from `NEEDS_CHAIN`, so four rows - `claude-gainer-ml-live`, `gha-quality-framework`, `multi-asset-scanner`,
`pick-data-quality-gate` - never had to declare an output chain, and the corpus counts `MASKED` as a defect
(a green run whose failed step was hidden).

**A rule covering three of four defect tokens is a rule with a hole in it.** `MASKED` is now in the set: **19 of 19**.

Their chains, derived the same way:

| workflow | writes | readers | state |
|---|---|---|---|
| `claude-gainer-ml-live` | `claude_gainer_ml/tracker/claude_live_picks.json` (**148 B**) | **21** | `empty-producer` |
| `gha-quality-framework` | `GHACTIONS_LIVE/gha_quality.json` (107 KB) | 1 | `none` |
| `multi-asset-scanner` | `alpha_engine/data/active_picks.json` (107 KB) | **117** | `none` |
| `pick-data-quality-gate` | *(none - consumes `closed_picks.json`)* | 120 | `none` |

**21 readers consume a 148-byte file.** `claude_live_picks.json` holds an empty picks array (`picks: []`), and
twenty-one files read it - watchdog, feed-health monitor and others. Every downstream count that trusts it is counting
nothing, and the workflow's own log says why: *"No model .joblib files - scanner SKIPPED"*, followed by a green job.

`multi-asset-scanner` is the most-read artifact in the corpus at 117 readers, and its masked step is the
`Build variation portfolios` TypeError already recorded in its review: the picks publish while the variation layer
silently produces nothing.
