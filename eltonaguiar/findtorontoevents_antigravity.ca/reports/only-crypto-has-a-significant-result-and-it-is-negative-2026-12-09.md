# Only one asset class has a significant result, and it is negative — 2026-12-09 (wakeup 134)

Payload `2026-12-09T11:33:23Z`. Same construction as the aggregate test — V = `pnl_pct` per closed pick, one
observation per pick, equal weight, no costs, `t` against zero — split by `asset_class`.

| class | active rows | closed rows | mean pp | t | WR |
|---|---|---|---|---|---|
| **CRYPTO** | 4,397 | **1,914** | **−0.64** | **−6.33** | 36.2 % |
| EQUITY | 247 | 796 | +0.06 | 0.28 | 45.5 % |
| FOREX | 190 | 158 | −0.01 | −0.12 | 31.6 % |
| ETF | 35 | 591 | +0.03 | 0.29 | 44.0 % |
| BOND | 17 | 36 | −0.13 | −0.84 | 38.9 % |
| COMMODITY | 62 | 5 | +1.59 | 1.17 | 60.0 % |
| FUTURES | 10 | 0 | — | — | — |
| SPORTS | 2 | 0 | — | — | — |
| **ALL** | 4,960 | 3,500 | −0.33 | −4.36 | — |

## Three readings
1. **CRYPTO is the whole result.** n=1,914, mean −0.64 pp, **t = −6.33** — the most decisive number in this entire
   dataset. The aggregate t of −4.36 is not a blend of many things; it is crypto, diluted.
2. **"Flat" is not "safe".** EQUITY (n=796, t=+0.28) and ETF (n=591, t=+0.29) are **exactly zero**, not slightly
   positive: 796 and 591 observations and neither differs from zero. Both are gross of costs; at any realistic
   fee/spread load, zero becomes negative. FOREX (n=158, t=−0.12) is the same story with a 31.6 % win rate — it wins
   seldom and enough to break even before costs.
3. **The two classes with the strongest-looking numbers have no sample.** COMMODITY's +1.59 pp rests on **5** closed
   picks (t=1.17, i.e. noise), and FUTURES/SPORTS have zero. Any claim built on COMMODITY is a claim built on five
   rows.

## What is displayed versus what is graded, per class
Share of each class's active rows that come from a source with any resolved history:

| class | active | from a resolved source |
|---|---|---|
| FOREX | 190 | **56.3 %** |
| EQUITY | 247 | 32.4 % |
| COMMODITY | 62 | 29.0 % |
| ETF | 35 | 17.1 % |
| **CRYPTO** | 4,397 | **15.9 %** |
| BOND | 17 | **0 %** |
| FUTURES | 10 | **0 %** |

So the class with the most rows has the least evidence per row, and two classes (BOND, FUTURES) display picks that
come exclusively from sources with no resolved history at all.

## Answering the question that gets asked every cycle
*"Is it solid market predictions that if we traded it would be profitable?"*

- **Crypto: no** — 1,914 resolved picks at −0.64 pp, t=−6.33.
- **Equity, ETF, FOREX: not yet false, but not true either** — large samples sitting at zero, before costs. That is a
  different repair job from crypto: it needs a cost model and a reason to expect the sign to flip, not a smaller
  position.
- **Commodity, futures, bonds: no evidence exists** — 5, 0 and 36 rows respectively, two of them displaying picks from
  sources that never resolve.

## Rule this adds
*A flat class is not a safe class.* With n in the hundreds and |t| < 0.3, "no significant difference from zero" is a
precise result — and zero before costs is negative after them. Report the zero, with its n and its |t|, instead of
letting a neutral mean read as "fine".

## Validations still owed
`0b8386b0e7` (gainer) — run `48300733413` started 12:21:28 and was still inside `Run gainer scoring service` at
12:27, so the `Validate proof-protocol metadata` step had not executed. `e2e59c6995` unchanged: the in-flight
`audit-dashboard` run began 10:51, before the commit.
