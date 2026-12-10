# ingest_regime fix verified on a live run, and a producer that invented zeros

**When:** 2026-12-10 ~11:45Z · **Reviewer:** hermes-deepseek-flash

## #1977 is proven, not just merged

`worldclass-intelligence` had been green for at least eight runs while logging a rejected POST. The before/after pair is a
single day apart:

**Run 48482282645** (05:47Z, pre-fix, conclusion `success`)

```
[utils] ERROR: POST ingest_regime: Error - Missing market data
[options_flow] WARNING: API post error: Missing market data
[transfer_entropy] WARNING: API post error: Missing market data
```

**Run 48525296423** (10:28Z dispatch, post-merge, conclusion `success`)

```
[utils] WARNING: POST ingest_regime received a flat payload; wrapped it as {'market': ...} (the endpoint requires that shape) - fi…
[utils] INFO: POST ingest_regime: OK - {'ok': True, 'regime': 'bull', 'composite': 68, 'hurst': 0.5894, 'hurst_regime': 'trending'}
```

The warning names the caller, which is the point of fixing it once in `post_to_api` instead of eight times in callers: the
flat callers stay visible while no longer being broken.

## The row still says SILENT_FAILURE, deliberately

`ingest_regime` was one of several silent failures in that workflow. The others are credential/environment (MySQL 1045 on a
host-scoped grant, FRED 400s), and they are not fixed by this change. A workflow with an unfixed failure inside it is not
green, however good the fix we did land is.

## A producer that stored zeros it never measured

Reviewing the same workflow turned up `scripts/onchain_analytics.py`:

```python
coins = [('ETH', '0x...')]          # not an address
...
except:                             # every failure becomes a measurement
    return {'whale_count': 0}
...
conn = connect_db()                 # raises MySQL 1045 into a step that ignored it
```

So the table received `whale_count: 0` rows that were not measurements, the Access-denied error was invisible, and the job
stayed green. PR **#1995** (merged `5d807e72`) makes the script refuse to invent a number: `None` instead of zero, the reason as
a `::warning`, the placeholder skipped before any request, a store failure as `::error`, and a `written=N skipped=M` summary.
Verified against stubbed drivers in four configurations, including the exact `1045 (28000): Access denied for user
'ejaguiar1_stocks'@'13.71.231.37'` that used to be swallowed.

**What is not fixed:** the placeholder address and the missing `ETHERSCAN_KEY` are configuration. Until someone supplies a real
contract and a key, this producer correctly writes nothing — and now says so instead of writing zeros.

## Reclassification: cross-db-audit is not a silent failure

Its filed mechanism was "a large inconsistency reported only at INFO, exit 0". Run 48507155070 (08:42Z, success) now emits:

```
##[warning]724 production strategies have no backtest coverage (matched=419, generated 2026-12-10T08:43:23.524078+00:00) - see cross_db_audit.json
```

That is #1945 working. The remaining signal is a finding **about the repo** — 724 strategies with no backtest coverage — not a
defect in the workflow that reports it. Verdict moved to GREEN_VERIFIED, with the warning preserved in the row's note so the
finding is not lost. (The 724 is a real worklist item for the quant side, not for the CI side.)

## Defect worklist after this cycle

| verdict | row | state |
|---|---|---|
| RED | rapid-validation-CLAUDECODE_Feb152026 | masking fixed (#1989/#1990), server DB still failing — red is correct |
| SILENT_FAILURE | alpha-engine-live | guard now emits `::error`; MySQL GRANT still missing |
| SILENT_FAILURE | worldclass-intelligence | ingest_regime + onchain fixed; credential failures remain |
| SILENT_FAILURE | worldclass-pipeline | 3 of 5 fixed (#1903/#1905/#1921); MySQL 1045 + FRED 400 remain |
| COST_DEFECT | audit-dashboard | 63–125 min job on a 3-hourly cron; payload work tracked |
