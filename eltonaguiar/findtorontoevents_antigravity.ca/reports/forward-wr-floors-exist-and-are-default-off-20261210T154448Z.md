# The forward-WR floors exist, are correct, and are switched off by default

**Measured 2026-12-10T15:44:48Z** against the live payload and `audit_trail/quality_gates.py` on `main`.

## The class picture (3,500 closed rows)

| class | N | WR | mean gross |
|---|---|---|---|
| **CRYPTO** | **1,898** | **37.1%** | **−0.583%** |
| FOREX | 165 | 30.9% | −0.005% |
| **EQUITY** | 801 | 45.6% | **+0.062%** |
| **ETF** | 593 | 43.8% | **+0.030%** |
| BOND | 36 | 38.9% | −0.126% |
| COMMODITY | 7 | 57.1% | +1.462% |

"The book loses money" is really **"crypto loses money."** Crypto is 54% of the rows and the only materially negative class;
**EQUITY and ETF are gross-positive at N=801 and N=593** (net −0.178% and −0.210% at a 0.24% cost — cost, not edge, is what sinks
them).

## The worst strategy is still emitting

`extreme_fear`: 188 rows, **100% CRYPTO**, WR **29.3%**, gross **−2.053%**, contributing **−431 pp** — 23% of the book's entire
−1,874 pp. Its newest closed row is **today, 2026-12-10T04:18:20Z** (BTC, −5.71%); **69 rows this month**. It is not retired.

Its own fields say it should be filtered: `forward_wr 38.4`, `forward_trades 544`, `wf_verdict FAILING`, `trust_score 1`.

## Why the floor does not catch it

The rule is right there and correct — I checked the units first (a percent-vs-ratio bug would have explained everything, and
`_ratio()` does divide by 100, so no):

```python
# quality_gates.py, inside passes_active_gate (~line 9093)
if (asset_class == "CRYPTO"
        and os.environ.get("PER_ASSET_QUALITY_ACTIVE_PERMISSIVE", "1") == "0"):   # <-- default "1"
    if (edge_trades >= ACTIVE_CRYPTO_MIN_FORWARD_TRADES      # 50
            and 0 < edge_wr < ACTIVE_CRYPTO_MIN_FORWARD_WR   # 0.40
            and not _pair_exc_active):
        return False
```

**Both the CRYPTO and the non-CRYPTO forward-WR floors are gated on `PER_ASSET_QUALITY_ACTIVE_PERMISSIVE == "0"`, and the
default is `"1"`.** So the floors are implemented, tested-looking, and **never execute in the default configuration**.
`extreme_fear` at 0.384 WR on 544 trades would be rejected the moment that variable is `0`.

The file states why, and it is a real trade-off rather than an oversight:

> `# Philosophy: ALL crypto picks reach the dashboard. Quality is expressed through score (sort order), not visibility. The
> previous 7-filter hard-gate rejected 96% of picks (364 → 14), starving the dashboard.`

So visibility was chosen over quality, deliberately — and the closed book is the bill: **crypto at −0.583%/trade over 1,898
rows**.

## The recommendation, with its price

Set `PER_ASSET_QUALITY_ACTIVE_PERMISSIVE=0` (globally, or gate it to CRYPTO first). One environment variable turns on floors that
already exist and are already correct.

**The documented cost:** the previous hard gate cut displayed picks 364 → 14. That is the thing to decide about, not the code.

I have not changed it: flipping a flag that empties the dashboard is an owner decision, and the flag's own comment records that
someone already tried the strict setting and reverted it once. What this cycle adds is the measurement that makes the trade-off
concrete — **strict floors would remove a strategy that is 23% of the book's losses and still emitting today.**

## Also measured

**5 of the 11 active rows on display carry `_gate_passed: False`** (45%): `pm_macro_expansion`, `regime_terminal` ×2,
`regime_strong_bull`, and `rs-breakout-scout` (XLV) — that last one is the only large-sample net-positive strategy in the book,
shown with a failed gate.
