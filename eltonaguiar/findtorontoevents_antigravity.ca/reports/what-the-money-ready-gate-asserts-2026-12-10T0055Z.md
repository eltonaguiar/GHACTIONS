# What the blocking money-ready gate actually asserts today

**Run `48443131235`, dispatched on `main` 2026-12-10T00:49Z, conclusion success.** Dispatched because the gate had not run
successfully since 2026-12-09T10:48Z - its `paths:` list is five files, so a green badge was 14 hours old.

## It passes, and the pass is vacuous

```
ci_gate_money_ready_vs_registry: no MONEY_READY classes — PASS
```

The gate compares two things only when a class is declared MONEY_READY: whether `pf_registry` rates it above the Tier-2
PF floor, and whether it breaches `money_ready`'s own concentration limit. **No class claims MONEY_READY**, so there is
nothing to compare. That is the correct state - the system endorses nothing - but it means a green badge here reports
"no claim", not "claims verified". A future MONEY_READY declaration is what turns this into a real test.

## It ran with degraded inputs

| input | state |
|---|---|
| `FRED_API_KEY` | **not set** - "macro inputs disabled: fredgraph_csv unavailable (FRED backend exceeded 30s timeout)", "all FRED backends failed for DTWEXBGS" |
| `BINANCE_FUTURES` | "Binance Futures ping failed - BINANCE_FUTURES_DISABLED=True for this session" |

So the verdict this gate validates was computed without macro series and without Binance futures. Neither is fatal to a
consistency check between two files, but a MONEY_READY decision computed on partial macro inputs would need that caveat
attached to it.

## The DSR gate skipped four classes - honestly

```
[money_ready_verdict] WARNING: DSR gate SKIPPED for UNKNOWN   -- no n_trials baseline
[money_ready_verdict] WARNING: DSR gate SKIPPED for MEME      -- no n_trials baseline
[money_ready_verdict] WARNING: DSR gate SKIPPED for PENNY_STOCK -- no n_trials baseline
[money_ready_verdict] WARNING: DSR gate SKIPPED for MUTUAL_FUND -- no n_trials baseline
```

`NB_TRIALS_BY_CLASS` covers **seven** classes - COMMODITY 3, CRYPTO 14, FOREX 6, EQUITY 19, ETF 12, BOND 2, FUTURES 3 (the
last four measured 2026-11-21). A class without an entry returns `{"ok": None, "skipped": True}` and prints the warning.

That shape is a **fix, not a bug**: the source comment records that before 2026-11-21 the lookup defaulted to 1, which
applies zero multiple-testing correction - "EQUITY/ETF/BOND published a confident-looking DSR that had never been
deflated, and the classes with no trial accounting were the ones most likely to look clean". `ok: None` cannot be
mistaken for a pass.

## What is published sits entirely inside the baselined classes

Checked against the live payload rather than assumed:

| surface | rows | in a class with no DSR baseline |
|---|---|---|
| `recent_closed` | 3,500 (CRYPTO 1,896, EQUITY 801, ETF 593, FOREX 165, BOND 36, COMMODITY 9) | **0** |
| active picks | 16 (ETF 7, CRYPTO 2, EQUITY 2, FOREX 2, COMMODITY 2, BOND 1) | **0** |

So no published pick is unassessable today. The latent gap is the inverse: if a MEME, PENNY_STOCK or MUTUAL_FUND pick is
ever emitted, its DSR cannot be computed - and this gate would still pass, because such a pick is not MONEY_READY. The
warning is the only trace, and it is on stderr in a run nobody watches.
