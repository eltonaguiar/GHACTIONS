# The `/audit` headline is honest now - verified by rendering it, not by reading the payload

## The stale claim this corrects

Two corpus documents still carry: *"/audit headline is +162.62% while the raw ledger is -1,979.83% ... the basis is in
the payload but not on the page - a labelling defect on a page built to prevent exactly this."*

That was true when it was written. It is not true now, and carrying it forward would be the same failure the corpus
exists to catch: a confident defect claim that nobody re-checked.

## What the page actually renders

Opened `https://findtorontoevents.ca/audit/` in a browser and read the headline card as a reader sees it (payload
`generated_at 2026-12-10T01:21:10Z`):

```
TOTAL PNL (COMPOUND)   -98.01%
  Σ per-trade %: +43.78%        excl. outliers (Σ, capped): +4.05% (17 capped)
  basis: rolling-100 compounded equal-weight (bounded)
  full ledger: -99.00%
```

Every element the earlier finding said was missing is present:

| what was missing | what is there now |
|---|---|
| the basis | `basis: rolling-100 compounded equal-weight (bounded)` |
| the full-ledger counterpart | `full ledger: -99.00%` |
| the additive cross-check | `Σ per-trade %: +43.78%` and `excl. outliers (Σ, capped): +4.05% (17 capped)` |
| a headline that reflects the book | **-98.01%**, not a positive number |

The payload confirms the same basis: `total_pnl_pct_compounded_ew = -99.0`, `total_pnl_pct_compounded_rolling_100 = 26.96`.
The headline raises the bounded rolling figure (-98.01 after the ±2% cap) and states the full ledger beside it. The
`+162.62%` the old note cites is not on the page in any form.

## Two further honesty features that were not on the page before

```
⚠ DATA INTEGRITY FAILURE — DO NOT TRADE ON THESE NUMBERS
   Failing checks: open bloat, ghost rows. Ghost rows: 24,066.
headline covers 59.63% of 15,753 closed
excluded 6,360 of 15,753 (40.37%) — 84.33% CRYPTO, 12.34% EQUITY, 2.39% FOREX, 0.40% ETF
```

So the page now says, unprompted, that its own numbers are not tradeable and what fraction of the book the headline
covers. For the question *"is this a solid prediction you could trade?"* that is a better answer than any headline number:
the dashboard says no.

## What my own arithmetic adds

Compounding all 3,500 rows of `recent_closed` in order, with or without the page's ±2% per-trade cap, gives **-100.00%** -
the book wipes an account out. The page's `-98.01%` headline is the same story with bounds applied. There is no reading of
the payload in which the book is profitable, and the page does not claim one.

The one number that can mislead a skimmer is `summary.total_pnl_pct = 26.96` if anything renders it without the rolling
label. In the rendered card it is not shown at all; the label carries through. Recorded here so a future reader who finds
that field does not mistake it for a total.

## Not fixed by this note

The data-integrity failure itself: 24,066 ghost rows and open bloat. The page correctly refuses to call its numbers
tradeable while they exist. That is a producer-side defect, tracked separately, and this note deliberately makes no claim
that it is fixed.
