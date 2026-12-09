# What the 48-a-day cohort actually writes — and a warning that could not warn — 2026-12-09 (wakeup 140)

Eighteen workflows run at ≥ 48 times a day. I traced each one's committed output to a consumer.

## The census
| workflow | runs/day | its output | consumers |
|---|---|---|---|
| `meme-scanner-v2` | **176** | a PHP API on the live site (`meme_scanner.php`), not git | external |
| `realtime-challenge` | 96 | `data/realtime_challenge…` | 4 |
| `signal-engine` | 49 | `data/audit_trail.db` | 19 |
| `winner-pattern-scanner` | 48 | `alpha_engine/data/active_picks.json` | **4,101** |
| `momentum-catcher` | 48 | `alpha_engine/data/active_picks.json` | **4,101** |
| `now-scanner` | 48 | `findcryptopairs/now.html` (a page) | 22 |
| `regime-terminal` | 48 | `alpha_engine/data/hmm_regime.json` | 13 |
| `quan-engine-live` | 48 | `quan_engine/data/active_signals.json` | 9 |
| `polymarket-signals` | 48 | `alpha_engine/data/prediction_market_picks.json` | 5 |
| `cross-aggregator` | 48 | `cross_aggregation/data/consensus_outcomes.json` | 4 |
| `alpha-gainer-capture` | 48 | `alpha_engine/data/gainer_capture_picks.json` | 2 |
| `crypto-intraday-sim` | 48 | commits via `safe_commit_push.sh` | — |
| **`quan-engine-live`** | 48 | `quan_engine/data/market_analysis.json` | **0** |
| **`regime-terminal`** | 48 | `STOCKS/competition/.regime_cache.json` | **0** |
| **`tv-paper-tpsl-watchdog`** | 48 | nothing — see below | **0** |
| **`ops-log-audit`** | 48 | nothing — log text only | **0** |

Two files are written 48 times a day and read by **no file in the repo**: `quan_engine/data/market_analysis.json` and
`STOCKS/competition/.regime_cache.json`. That is a concrete candidate list for a cadence cut.

## `tv-paper-tpsl-watchdog` is triply inert
1. **Its input has never existed.** The guard exits 0 unless `alpha_engine/data/tv_paper_positions_snapshot.json`
   exists. That path is **not on main**, and no commit in the window has touched it. Every run prints *"watchdog in
   standby mode"* — 48 times a day.
2. **Its violation signal could never surface.** The echo read
   `echo "::warning ::TV paper TP/SL violations detected — see job log."` — a space between `warning` and `::`.
   GitHub parses `::warning::message` only, so this was plain log text, never an annotation. It was the file's **only**
   annotation string: 0 valid, 1 malformed.
3. **It cannot fail.** The step carries `continue-on-error: true`, and the shell ends in `exit 0` after the warning.

**Landed `eeec7d95f`:** the annotation is now `::warning::`. That is the one of the three that was unambiguously a bug —
a warning that could not warn. The other two are documented in the file header and left alone: producing the snapshot
and letting a watchdog fail a run are both policy decisions, and a watchdog that cannot fail may be deliberate.

## `ops-log-audit` is a monitor whose product is its own log
It runs 48 times a day × 3 shards on the **gx10 self-hosted pool** — 144 jobs/day, no GitHub-hosted minutes — and its
documented design is a careful one: it reads the repo-level runs feed in 30 pages per shard (10 calls each, ~60/hour,
about 6 % of the 1,000/hour token budget) precisely because the obvious per-workflow design would have exhausted it.
Its output is printed text. Nobody consumes it; a human has to open a run to read it.

That is not waste in the same way as the two zero-consumer files — it is a diagnostic with no persistence. If the
intent is an audit trail, it needs to write one.

## Validations still owed
`e2e59c6995` and `4c7b2ce45` both wait on `audit-dashboard`. At 12:41Z run `48269989336` was at **110 minutes** of job
time (cap 145 → 13:16Z) with the FTP deploy step alone at **62 minutes**, and run `48301631632` (the 12:10 tick, sha
`fb707aa5e`) still **pending** behind it.

## Rule this adds
*A cadence is justified by a consumer, not by a name.* "Watchdog", "monitor" and "audit" are descriptions of intent;
none of them implies that anything reads the output. Trace each committed file to a reader before defending its
frequency — and check the annotation syntax, because `::warning ::` is silently inert exactly like an unread file.
