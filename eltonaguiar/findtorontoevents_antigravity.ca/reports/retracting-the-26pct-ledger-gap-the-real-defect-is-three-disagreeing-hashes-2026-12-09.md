# Retracting my "26% ledger gap" — the real defect is three disagreeing hashes — 2026-12-09 (wakeup 76)

## Retraction
At wakeup 75 I reported that the strategies page "discloses a 26% ledger gap": registry 106,785 vs
"csv trades" 79,365, and I concluded the sidecar is only the 74% record — which made me reverse my own
recommendation about dropping `evidence.trades` from the hub.

**That was wrong.** I counted the actual files at `main`:

| file | rows |
|---|---|
| `docs/strategy_hub/all_trades.json` | **106,790** |
| `docs/strategy_hub/trade_log.csv` | **106,790** (24 columns) |

Both sidecars are complete. There is **no gap between the registry and the ledgers**. The 79,365 was a
number printed on the page, not a property of the data.

So the sequencing I recommended at wakeup 69 stands: the hub's 28.4 MB `evidence.trades` is duplicated in a
complete sidecar, and dropping it is still the right move once someone accepts the contract change.

## The defect that is actually there: nothing agrees with the file
The page's audit pills and the manifest both carry identity anchors for `trade_log.csv`, and neither matches
the file:

| source | value |
|---|---|
| actual `trade_log.csv` sha256 | **462c99735dc167ca…** |
| page pill "csv sha" | **f40f65ec** |
| `ledgers/manifest.json` → `snapshot.trade_log_sha256_16` | **8c353ea47443f4e1** |

Same for the hub:

| source | value |
|---|---|
| actual `strategies_hub.json` sha256 | **d7c3fa90ec865493…** |
| `ledgers/manifest.json` → `snapshot.hub_json_sha256_16` | **823bd2aabac81cda** |

Three different values for one artifact, and two different values for the other. The pill's own tooltip says
*"independent audit re-read of trade_log.csv (snapshot; may lag the registry)"* — so a lag is disclosed, but
**no timestamp is given**, and the row count in that snapshot (79,365) is **27,425 rows behind** the file it
describes. A reader checking "is this audited" gets a yes for 74% of rows and cannot tell that the audit is
simply old.

## Why it matters, and what I am not claiming
The page's headline promise is *"Every number here is recomputable from strategies_hub.json and the per-trade
ledgers beside it."* A sha256 that no longer matches the file is the one thing that breaks recomputability
silently: you cannot tell a stale hash from a tampered file, and both look like "the audit passed".

I am **not** claiming the data is wrong. The ledgers are complete and consistent with each other
(both 106,790). The mismatch is in the *attestation layer*: the pill and the manifest were generated at an
earlier point and never refreshed with the artifact.

## The fix this implies (not landed)
The manifest and the pills should be regenerated **from the file they describe, in the same run that writes
it** — `write_all_trades`/`write_trade_log` already know the bytes they just wrote. Anything else is a second
source of truth for identity, which is what produced three hashes. Until then the page should print the
snapshot's timestamp next to the sha, so "may lag" has a magnitude.

## Live state
Regen `48252801810`: `in_progress`, in `Run exploration`, job 16 min.
Hub still `76170434`.
