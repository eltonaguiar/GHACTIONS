# Review: insider-trades-refresh

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** #31 (main, schedule, 2026-12-07T12:09Z)
**Run id:** 47817207793  (recovered 2026-12-09T22:30:56Z from the downloaded log archive of this run; archive filename is the run id, matched to the cited timestamp ±51.0s)
**Verdict: GREEN_VERIFIED** (weekly cadence: #30 11-30, #29 11-26 dispatch, #31 12-07 - the 12-07 latest run is normal, not stale)

## Evidence
| line | meaning |
|---|---|
| `[refresh_insider_trades] INFO: Done | tickers ok=119 fail=34 | rows upserted=1619 | open-market BUYS (P)=20` | real DB work: 1,619 rows upserted |
| `Commit: b8a594ea...` | pinned to the audited commit |
| 0 `::error` · 0 tracebacks · 0 swallow tails | clean log |

## Reading
This is the healthiest of the batch by evidence: it reports both its successes and its failures (`ok=119 fail=34`)
in one line, so a partial fetch is visible rather than swallowed. A 22% per-ticker failure rate is worth watching but
it is disclosed, and 1,619 upserted rows means the run did its job.

Note for the schedule reader: a gap of days does not mean the workflow stopped - it runs weekly.
