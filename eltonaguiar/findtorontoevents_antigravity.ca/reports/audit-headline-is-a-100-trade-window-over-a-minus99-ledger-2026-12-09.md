# The /audit headline is a 100-trade window over a −99 % ledger — 2026-12-09 (wakeup 100)

Read from the live payload (`findtorontoevents.ca/audit/data/dashboard_data.json`, 2026-12-09T09:47:36Z) and one
18-hour-old snapshot. Machine-readable copy: `_state/audit-headline-basis.json`.

## The payload publishes five numbers; the page shows one
`summary.pnl_headline.primary_basis` = **"rolling-100 compounded equal-weight (bounded)"**, with its own note:
*"last 100 resolved trades, 10 % per-trade cap; the headline"*.

| value | 2026-12-08 15:06Z | 2026-12-09 09:47Z |
|---|---|---|
| **`rolling_100_compounded_ew`** (the headline) | **+250.18 %** | **−11.25 %** |
| `raw_additive_sum` ("NOT a portfolio return") | −1,613.98 % | −2,096.46 % |
| `full_ledger_compounded_ew` | **−99.0 %** | **−99.0 %** |
| `full_ledger_compounded_ew_pre_floor` | −100.0 % | −100.0 % |
| `annualized_geomean` | **−99.9 %** | **−99.9 %** |

Two facts follow, and they are the answer to "is it solid prediction or a measurement artefact":

1. **The headline is a window, so it is not a track record.** The same metric on the same basis went **+250.18 % →
   −11.25 % in 18 h 41 m**. A number that can swing 261 points overnight measures the last 100 trades, not an edge.
2. **The full ledger is stable and catastrophic.** Compounded **−99.0 %** (floored at −99; pre-floor −100.0), annualised
   geomean **−99.9 %**, additive **−2,096.46 %**. Those three barely move between snapshots — because they cover
   everything, not a favourable window.

## 45 % of the rows never reach the headline
2026-12-09 snapshot: `total_closed_picks` **17,546**, `closed_excluded_from_headline` **7,961 (45.4 %)**, of which
`integrity_excluded` **6,173**. The payload is explicit that WR/PF are computed on wins+losses+flat only and
everything else is counted as excluded — that is defensible, but it means the page's headline describes the surviving
half.

## The disclosure gap, measured
The live `/audit` page **inlines** the payload, so the strings are present in the HTML — `rolling-100` 3×,
`additive` 7×, `basis` 23×. But they are never *rendered*: in the page's visible text the only "rolling" is about
walk-forward 30-day windows, the only "compound" is a `score ≥ 40 compound` filter and ROIC — and **`full_ledger`
appears 0 times in the entire HTML**.

So a reader sees a headline percent, with no statement that it is a bounded 100-trade window, and never sees −99 %.

## Fix is template-only
Every number needed already exists in the payload the page is built from:

```js
summary.pnl_headline.primary_basis                       // "rolling-100 compounded equal-weight (bounded)"
summary.pnl_headline.values.full_ledger_compounded_ew    // -99.0
summary.closed_excluded_from_headline                    // 7961
summary.headline_covers_closed_pct                       // 45.4 covers / 54.6 excluded
```

Render those four next to the headline and the page stops being able to mislead while being factually accurate.

**Not landed from here:** `audit_dashboard/template.html` is the live consumer surface for a workflow that is
currently running (`48244247771`, 3h+ in), and a template change would need its own regen + visual check. The finding
and the exact fields are recorded so whoever owns the template can apply it in one edit.

## Rule this adds
*A headline return is not a track record unless its window and its full-ledger counterpart are on the same screen.*
Any page whose primary figure is a rolling window over a ledger that compounds to −99 % is describing a selection,
not a strategy.
