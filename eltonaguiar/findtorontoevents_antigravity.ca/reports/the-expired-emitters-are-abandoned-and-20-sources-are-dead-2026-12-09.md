# The two "100%-expired emitters" are abandoned, not broken — and 20 sources are dead — 2026-12-09 (wakeup 73)

Following up the flag from wakeup 65. I described `signal_validation` (409 rows) and `copy_trader_highscore`
(108 rows) as "100% expired". Measured on the live payload (`dashboard_data.json`,
`generated_at 2026-12-09T01:25:03Z`), the reason is not expiry logic. Those sources **stopped producing
months ago**:

| source | rows | `age_hours` min–max | newest `signal_time` | status |
|---|---|---|---|---|
| `signal_validation` | 409 | **4,414 – 7,007 h** (184–292 days) | **2026-06-08T03:17:58Z** | EXPIRED ×409 |
| `copy_trader_highscore` | 108 | **4,756 – 6,350 h** (198–264 days) | **2026-05-24T21:19:26Z** | EXPIRED ×108 |

Nothing from either source for six months. They are not emitting expired rows — they are not emitting, and
nothing retires them.

## The pool is mostly archaeology
| raw rows older than | count | share of 4,829 |
|---|---|---|
| 7 days | 3,556 | **73.6%** |
| 30 days | 3,345 | 69.3% |
| 90 days | 2,468 | 51.1% |
| 180 days | 1,210 | 25.1% (3.08 MB of a 29.6 MB payload) |

**20 sources have a newest row older than 180 days**, including the entire evolver family
(`neat_neural_evolver`, `hyperparameter_dna_evolver`, `momentum_evolver`, `failure_evolver`,
`contrarian_evolver`, `multitf_evolver`), `signal_aggregator` (280 d), `prop_firm_strategies`,
`audit_ensemble`, `mercury2_fast`, `ai_challenge_scanner` and `ai_challenge_predictable` (268 d).

## What this means for "are the financial workflows providing value"
The honest answer is sharper than "the gate rejects 99.7%":
- **Live output is tiny**: 14 displayed picks from 1,378 non-expired candidates.
- **Roughly three-quarters of the candidate pool is a week old or more**, and a fifth of it is over six
  months old. The 29.6 MB payload that every page load downloads is mostly history.
- **Twenty emitters are effectively retired** but still counted as active sources. Any funnel statistic that
  groups by source — "which emitters produce", "how many sources feed the board" — is distorted by them
  unless it filters on freshness.

## The modified approach I would recommend (not landed)
1. **Age-cut the pool at build time.** Dropping rows older than 30 days removes 69.3% of `active_raw` and
   cannot change what is displayed, because every such row is already `EXPIRED` or below-gate. That is the
   single biggest payload reduction available, and unlike the compact-JSON change it has no serialization
   risk at all.
2. **Retire a source after N days of silence.** 20 sources would drop on a 180-day rule. A source with no
   new signal in six months is not a feed; leaving it in the pool makes the estate look broader than it is.
3. **Publish a per-source freshness field.** Right now a reader cannot tell a live source from an abandoned
   one without computing ages by hand — which is what I just did over 4,829 rows.

I did **not** land any of these. `active_raw` is a research dataset, not just page input —
`audit_dashboard/template.html` and `hc_filter.js` reference `active_raw` **zero** times, so the field's
consumers are the research tools, and silently deleting 69% of their rows is a data-contract change that
should be a recorded decision rather than a loop-time edit. The recommendation above is the decision
request.

## Live state
Regen `48252801810` (head `2b45eea5`): `in_progress`, currently in `Run exploration` at
10 min of job time.
Hub still `76170434` (2026-12-08T13:44:55Z).
