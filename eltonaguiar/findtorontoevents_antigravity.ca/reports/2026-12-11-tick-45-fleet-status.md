# Fleet status — 2026-12-11 03:40Z (tick 45)

## Headline

- **PR #2108 merged** 03:08:07Z as `cd6e5d83060d`; `test (3.12)` passed (run `48700821538`, 12m31s).
  The repo now has **0 open PRs**.
- **`worldclass-pipeline` promoted to GREEN_VERIFIED** on run `48643622286` — every defect the 12-10
  review listed is absent from that run's own output (details in its `reviews/2026-12-11-recovered-green.md`).
- **Corpus now: 460 rows — 400 GREEN_VERIFIED, 56 BY_DESIGN, 1 SILENT_FAILURE, 1 RED, 1 COST_DEFECT,
  1 NEVER_RAN.**
- **27 GREEN rows have a failed newest run** — 26 in the 2026-12-09T10:44–10:48Z zero-job burst at commit
  `73ce5df9`, 1 (`genome-evolution`) at `2fa28df0`. All `event: push`; no log to cite. Report:
  `reports/2026-12-11-tick-45-stale-greens.md`. Verdicts deliberately not downgraded — an unproven row is
  not the same as a red one, and rewriting 26 verdicts off a log-less startup failure would be inference.

## Runs

Window 02:43Z→03:40Z, 100 runs: **96 success, 3 in_progress, 1 failure**.

The single failure — `[torontoevent.net] Deploy Rise of the Claw` `48701603124` (02:53Z) — is a transient
FTP timeout, measured, not inferred:

```
02:59:45  torontoevent.net FTP attempt 4/4 failed after 45.0s: TimeoutError: timed out
02:59:45  torontoevent.net FTP failed after 4 attempts
##[error]Process completed with exit code 1.
```

Its next run `48701856868` (02:55Z trigger) succeeded, and the three before it were green. Not a defect.

## Verdicts changed this tick

| workflow | was | now | evidence |
|---|---|---|---|
| `worldclass-pipeline` | SILENT_FAILURE | **GREEN_VERIFIED** | run `48643622286`: zero 1045 / FRED 400 / Missing-market-data; optimizer 251d × 12 tickers; both regime posts `ok: true` |
| `alpha-engine-live` | SILENT_FAILURE | SILENT_FAILURE (note refreshed) | run `48685162579`: 406 and 1045 gone; `pm_momentum` 0 rows on 20× HTTP 410 with a masked `##[error]`; `dashboard_payload.json` absent |
| `alpha-engine-fast` | RED | RED (streak 8) | Bybit independently classified `geo-blocked` by `crypto_data_failover` in `48685162579` |

## Issues

- **#2107** — commented: #2108 merged; the issue stays open until the next 01:26Z emitter overlap shows no
  1205 and a step-8 span well under 601 s.
- **#1917** — commented: `sports_edge_finder` closing condition met on `48685162579` (connects, no 1045,
  reports a 95-day-stale `lm_sports_odds`); `worldclass-pipeline` also clean. `worldclass-intelligence` /
  `onchain_analytics.py` remains unverified.
- **#2090**, **#1984**, **#1966**, **#1931**, **#1843** — unchanged, no new evidence from this tick.

## Owner attention

1. **`lm_sports_odds` is 95 days stale** — newest `commence_time` 2026-09-07, 54,965 rows. The scanner now
   reports this honestly, but no +EV edge can be found from it. Needs the odds-ingest job restored, not a
   code change.
2. **`pm_momentum` — 20× HTTP 410** on `clob.polymarket.com/prices-history?market=4255890554350661695724949`.
   The old Gamma fix (#1918) did not cover this endpoint; the market id looks retired.
3. **`dashboard_payload.json` is gitignored** and the alpha-engine-live step exits on its absence —
   `[ERROR] No payload data found. Exiting.` Either fetch it in CI or drop the step.
4. **premiumIndex has no reachable provider on US runners** — Binance 451 and Bybit geo-block both hold;
   needs a keyed aggregator or the gx10 runner.
5. **`alpha-engine-live` emits a `##[error]` that does not fail the run** (00:59:27). Masking, by construction.
