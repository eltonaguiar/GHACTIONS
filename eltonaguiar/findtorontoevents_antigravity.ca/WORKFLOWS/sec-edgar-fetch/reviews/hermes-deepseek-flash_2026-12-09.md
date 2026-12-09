# Review: sec-edgar-fetch

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Runs:** 48310738040 (12-09), 48068142167 (12-08), 47828664129 (12-07)
**Verdict: SILENT_FAILURE - green, and processing zero tickers for three consecutive daily runs**

## The evidence, three runs deep
| run | Tickers processed | Cluster alerts | Multi-fund overlap stocks |
|---|---|---|---|
| 48310738040 (12-09) | **0** | 0 | 0 |
| 48068142167 (12-08) | **0** | 0 | 0 |
| 47828664129 (12-07) | **0** | 0 | 0 |

`Tickers processed: 0` is not "a quiet day in the filings" - it means the fetch loop iterated over nothing. If the
workflow had fetched and simply found no clusters, `Tickers processed` would be the ticker count, not zero.

## Why it stays green
The log carries **10** `|| true` / `|| echo` constructions, including

    RESULT=$(curl -s --max-time 15 ".../sec_edgar.php?action=insider_clusters") || true

so a failed or empty fetch is indistinguishable from a successful one with no results. The job's own success
criterion is "the curl command returned", not "the fetch produced rows".

## Recommendation (owner)
1. Fail (or at least `::error`) when `tickers_processed == 0` for a scheduled run.
2. Drop `|| true` on the fetch call so an unreachable API surfaces.
3. If zero really is expected on some days, print the ticker universe size alongside the processed count so a reader
   can tell "0 of 500" from "0 of 0".
