# `multi-asset-scanner`: the MASKED verdict was wrong, and it was failing for a real reason

## The verdict was reading the YAML, not the runs

The row carried **MASKED** because six consecutive steps have `continue-on-error: true`. That is the correct pattern here,
not a mask: step 6 ("Fail if any scanner step failed") reads `steps.<id>.outcome` - the value **before** the mask - and
exits 1 naming what failed. The two failures immediately before this review prove it fired:

```
run 48451988614  01:52Z   only failing step: "Fail if any scanner step failed"
                          ##[error]multi-asset scan steps failed: portfolio
run 48448383876  01:26Z   only failing step: "Fail if any scanner step failed"
```

So the workflow was failing correctly, 4 times in its last 40 runs, and the verdict was hiding that behind a token it
didn't earn.

## The real defect: a null confidence killed the entire output

Step 3's log:

```
[INFO] Loaded 105 total picks from: multi_asset_picks.json(10), ...
Building 5 portfolio variants from 105 picks...
  File "copy_trader_intel/variation_portfolio_builder.py", line 176, in apply_variant_to_pick
    if confidence > 1:
TypeError: '>' not supported between instances of 'NoneType' and 'int'
##[error]Process completed with exit code 1.
```

```python
confidence = pick.get("confidence", pick.get("score", pick.get("ml_score", 0.5)))
```

`dict.get(key, default)` returns the **stored value** when the key exists - including `None` - so the fallback chain never
ran. One pick with `"confidence": null` crashed the builder while it was still on the **first** variant, so the run
produced no variation portfolio at all. The price reads had the same shape (`float(pick.get("entryPrice", ...))` raises
on a present-but-null value).

**PR #1862** (merged `c80957b8`) makes a null fall through `confidence` → `score` → `ml_score` → `0.5` with a guarded
`float()`, and routes prices through `_price(*keys)`, which skips null/unparseable candidates.

Before/after on the **same** input (one pick with `"confidence": null`, one with all prices null, one `"72%"` string,
across all 5 variants):

| version | result |
|---|---|
| `origin/main` | `TypeError: '>' not supported between instances of 'NoneType' and 'int'` |
| fixed | no exception across 15 (pick, variant) pairs |

## A second defect in the same workflow

The push loop ended `bash safe_push.sh && break … sleep … done`. After five failed pushes the loop's exit status is the
last `sleep` - **0** - so the step was green with `alpha_engine/data` and `copy_trader_intel/data` never pushed. Same
class as PR #1854. **PR #1861** (merged `bcb14c95`) adds a `pushed` flag and `exit 1`; negative test with an
always-failing push returns **rc 0** before and **rc 1** after.

Honest note: the first validation run for #1861 failed at *the portfolio step* - the pre-existing defect - and
"Commit and push changes" was **skipped**, so that run did not exercise the change at all. It was merged only after
#1862 landed, and validated by the run below.

## End-to-end validation

Run **48454058935** (main, `bcb14c95`), dispatched after both merges: **15/15 steps success**, including
"Commit and push changes", with step 3 building every variant from 115 picks:

```
conservative accepted=27 · moderate 46 · aggressive 48 · scalper 105 · swing 18
```

`accepted=N` is how many picks cleared that variant's confidence gate - not a performance measure. Whether the
portfolios make money is the closed-book question (N=3,500, mean −0.311%), and this change says nothing about it.
