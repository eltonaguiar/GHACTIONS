# Review - PR #2458 CRYPTO per-strategy demotion - REQUEST CHANGES (approach approved)

Date: 2026-12-17 19:40 EST
PR: eltonaguiar/findtorontoevents_antigravity.ca#2458 (head fix/crypto-momentum-demote, MERGEABLE/CLEAN, 3 files +99/-0)
Review posted as COMMENTED review (not merged - owner's call).

## How the claims were verified
Re-derived every CRYPTO row from `alpha_engine/data/walkforward_results.json` on main
(FETCH_HEAD 8f47e363, generated_at 2026-12-17T20:58:47Z, 18 CRYPTO rows) rather than trusting the PR body.
Checked that BLOCKED_ASSET_STRATEGY_PAIRS is consumed by exact strategy-name match, so a name absent from
the data is a silent no-op.

## Findings
1. Direction is right: it is a per-strategy demotion, not a class block. Keepers stay unblocked
   (prediction_market_consensus, clone_hl_copy_lb_None, luxalgo_confluence OOSsh +0.21).
2. DEAD ENTRY: ("CRYPTO", "macd_rsi_m048") - no such strategy. Real name is mega_mutation_macd_rsi_m048,
   OOSsh -3.906, MARGINAL, still unblocked. The new test pins the misspelled name, encoding the typo.
3. DEAD ENTRY: ("CRYPTO", "crypto_signal_engine") - no longer present in the file.
4. CONTRADICTS ITS RULE: rsi-divergence-scalp-scout is blocked but now reads OOSsh +3.595 (was -22.6 at PR time).
   JSON regenerates daily - drift, not a PR error - but re-check before merge. Argues for deriving the
   blocklist from the file instead of hand-copying numbers.
5. Also unblocked with negative OOS: unknown (-9.14, FAILING).
6. Several quoted numbers are stale vs current data (crypto-bb-squeeze-scout -64.1 vs -15.1 claimed;
   crypto-momentum-scout -56.6 vs -48.3).

## Decision
Approve the approach; request the two dead entries be fixed or dropped before merge. No merge performed.

## Not done
- Did not merge (owner's call), pushed no branch.
- Did not review #2457 or #2460 this tick (one unit per tick).
