# Consumer claims re-tested repo-wide — three confirmed, and `qa-market-validation` re-assessed — 2026-12-09 (wakeup 143)

Yesterday's retraction showed that a negative from a sparse checkout is not a negative. So I re-tested every standing
"nobody reads this" claim with **GitHub code search across the whole repo**, using the **exact filename** rather than a
stem.

| claim | refs found | consumers | verdict |
|---|---|---|---|
| `qa_market_validation.json` (from `qa_ledger.py`) | 6 | writer, 2 prose updates, docs inventory, its own `.bak`, its own workflow | **CONFIRMED — no consumer** |
| `REAL_CHALLENGE_RESULTS.json` | 8 | `real_2hour_challenge.py` (writer), 2 workflows, corpus metadata, docs — **no page** | **CONFIRMED** |
| `tv_paper_positions_snapshot` | 4 | reader + guard + `AGENT_BUS.md` + docs — **0 creators** | **CONFIRMED** |
| `quan_engine/data/market_analysis.json` | 6 | runtime dashboard fetch + published to `_site/` | **REFUTED yesterday** |
| `STOCKS/competition/.regime_cache.json` | 6 | runtime dashboard fetch + `ml_signal_ranker.py` | **REFUTED yesterday** |

Two refuted, three confirmed. The method is the same in all five rows; what changed between yesterday and today is
**scope** (whole repo) and **precision** (exact filename). That is the difference between a finding and a guess.

## `qa-market-validation` deserves a better description than "no consumer"
I previously framed it as 2,177 minutes a month writing an unread file, and left the cadence as an owner decision. Four
measurements sharpen that considerably:

1. **The detector can fire.** `tools/qa_ledger_selftest.py` asserts, case by case, that MISMATCH, PRICE_DIVERGENCE,
   STALE_SNAPSHOT, SELF_INCONSISTENT, UNPRICED and QUARANTINE_LEAK each produce `rc == 1` on a constructed bad input.
   So a zero-flag report is *meaningful silence*, not an unplugged detector.
2. **It is currently passing.** 12 sampled snapshots from **2026-12-06 00:48 to 2026-12-09 12:25** (~3.5 days, every 8th
   commit of 100) all report `n_picks` 182–183 with **`flag_counts: {total: 0, critical: 0}`** and `flags: []`.
3. **A critical finding would turn the run red.** The step is a bare `run: python tools/qa_ledger.py` — no `|| true`, no
   `continue-on-error` — and the artifact commit below it carries `if: always()`, so the JSON is published even when the
   ledger fails. The exit code is wired; the alarm is the run status.
4. **The one red in its recent history never ran.** `48284355539` (push, 10:45) returned **zero jobs** — a startup
   failure, not a flag. The surrounding runs are green: `48300069126` 12:17 success, `48293740104` 11:40 success,
   `48288807369` 11:11 success.

So this is not wasted computation: it validates **183 published picks per hour** with a detector proven to fire, and it
has been clean for the sampled window. The defect is narrower and different from what I said: **the red channel is weak**
— a single red among 442 workflows, in an estate where 27 % of `audit-dashboard` runs fail, is close to invisible, and
nothing links the ledger's status to the publish it validates (no `needs:` in `audit-dashboard.yml`).

The cheap improvement is therefore *not* a cadence cut. It is to surface one line where the picks are actually looked at
— "market validation: 183 picks, 0 flags, checked HH:MM" — or to wire the `needs:` edge so a red ledger blocks the
publish. Both touch the deploy path or the page build, so both stay owner decisions, but they are now stated as
**channel** fixes rather than a cadence argument.

## Three silences that must not be confused
This is the generalisable part, and it is where my earlier framing went wrong:

| silence | meaning | correct action |
|---|---|---|
| detector cannot fire | the check is dead; zero flags proves nothing | prove it fires before trusting a single zero |
| detector fires clean | the data is passing | keep it; this is a working gate |
| detector's red nobody sees | the check works but the alarm has no audience | fix the channel, never the cadence |

Treating the second or third as a no-op is how a working safety check gets deleted for "cost". The selftest is the only
thing that separates row one from row two, so **a gate without a negative test is indistinguishable from a disabled
gate**.

## Rule this adds
*A clean result from a proven detector is an asset; a clean result from an unproven detector is an absence of
information.* Check which one you have before recommending a cut.
