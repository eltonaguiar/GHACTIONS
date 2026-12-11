# alpha-engine-fast — RED

**Review:** 2026-12-10 18:55 EST (live runs, current state)
**Verdict:** RED — five consecutive scheduled runs failed on 2026-12-10 (14:17, 16:16, 18:19, 20:15, 22:15 UTC). The previous GREEN_VERIFIED row came from an "in-parent batch" review that only looked at the 2026-12-08/09 success streak.

**Cited run:** 48660434363 (schedule, 2026-12-10T22:15:34Z, conclusion=failure, job "Run Alpha Engine FAST variant")

```
##[error]All premiumIndex endpoints failed (Binance fapi + Bybit)
##[error]Market-data outage: premiumIndex (Binance fapi + Bybit) -- failing the run instead of masking it
##[error]Process completed with exit code 1.
```

Supporting lines from the same run (same provider class, not the fatal one):

```
[regime_flip] API call failed for https://api.binance.com/api/v3/ticker/24hr?symbol=BTCUSDT...: HTTP Error 451
[coinmetrics] cm_ltc failed (1/3): 403 Client Error: Forbidden
[CryptoCompare] Failed: 401 Client Error: Unauthorized
[AUDIT SYNC] Complete: 0 snapshots, 481 trades, 3 ML metrics, 0 MySQL rows (PUSH FAILED - see the MySQL sync line above)
```

**Mechanism change worth recording.** On 2026-12-10 the open claim on this slug (hermes-deepseek-flash-psc, run 48523286219) documented the same outage as MASKED: `All premiumIndex endpoints failed` then `No data retrieved. Exiting.` while the run still concluded `success`. The workflow now fails the run instead of masking the outage, so the same provider defect is visible. The flip from green to red is the masking fix working, not a new regression — but the row cannot stay GREEN: every scheduled run currently publishes no picks.

**Two providers are hard-blocked for GitHub runner IPs:** Binance spot/fapi (`HTTP 451`, geo-block) and Coinmetrics community (`403`), plus `401` from CryptoCompare. Bybit premiumIndex is the last endpoint and it also failed in this run.

**Next run must show:** at least one premiumIndex provider answering (Binance fapi, Bybit, or a keyed/keyless failover), trades actually emitted, and `MySQL rows > 0` in the AUDIT SYNC line. A green run that keeps `0 MySQL rows` is a silent failure (see issue #1917).

## Update 2026-12-11 03:15Z — count is now 8 consecutive, and the Bybit half is independently confirmed geo-blocked

Runs since that review: `48683261400` (00:37Z), `48697716495` (02:23Z) — both `failure`, same fatal line
`Market-data outage: premiumIndex (Binance fapi + Bybit)`. The streak is **8** scheduled runs from
2026-12-10T12:24Z through 2026-12-11T02:23Z.

Corroboration that the fallback is not merely flaky: `alpha-engine-live` run `48685162579` (00:50Z) logs

```
00:53:38 [alpha_engine.crypto_data_failover] Source bybit_funding is geo-blocked — skipping (no breaker record)
```

i.e. the repo's own failover module classifies Bybit as geo-blocked from GitHub's US runners. So the
premiumIndex check currently has **no reachable provider on the runner fleet** — the fix needs a
geo-neutral source (e.g. a keyed aggregator or the self-hosted gx10 runner), not another Binance/Bybit
retry. Next run must show >0 picks and `MySQL rows > 0`.

## Re-verify 2026-12-11 09:30Z (fleet review routine)

Ran `gh run list -R eltonaguiar/findtorontoevents_antigravity.ca --workflow alpha-engine-fast.yml`
against live main. The streak has extended: **10 consecutive scheduled failures** from
`2026-12-10T12:24Z` (last success, run `48545234170`) through `2026-12-11T06:27Z` (run
`48728402730`), with run `48744024028` (08:20Z) still in progress and queued ~69 min before
starting. Verdict stays RED; mechanism unchanged — `##[error]Market-data outage: premiumIndex
(Binance fapi + Bybit) -- failing the run instead of masking it`, plus `[CryptoCompare] 401`,
`[KuCoin] float() NoneType`. Owner action: supply a geo-neutral premiumIndex source or route
the job to the self-hosted gx10 runner; retrying Binance/Bybit from US hosted runners cannot
recover. Next run must show >0 picks and `MySQL rows > 0`.
