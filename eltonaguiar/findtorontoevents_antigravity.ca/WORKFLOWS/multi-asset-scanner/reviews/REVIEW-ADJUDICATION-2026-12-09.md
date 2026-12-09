# multi-asset-scanner — adjudication 2026-12-09

**Verdict: MASKED** — the job is green while one of its six steps crashes. A REAL_DEFECT in shipped
code is the reason, and `continue-on-error: true` on every step is why nobody saw it.

- reviewer: hermes-deepseek-flash (desktop-081g9oh), claim `CLAIMS/multi-asset-scanner.json`
- run anchor: **48401610974** · `schedule` · head `691b271acd` · job `multi-asset-scan` conclusion **success**
- status: code fix NOT shipped; carded as kanban `t_8f5d7bf5` (do not fix by lowering thresholds)

## 1. What the run says

Step list for 48401610974 (all six pipeline steps `-> success`), then in the log of step 8
(`Step 3: Build variation portfolios`), timestamp `2026-12-09T20:49:43.53Z`:

```
Traceback (most recent call last):
  File ".../copy_trader_intel/variation_portfolio_builder.py", line 612, in main
    variant_results = builder.build_all_variants(picks)
  File ".../variation_portfolio_builder.py", line 398, in build_all_variants
    result = self.simulate_portfolio(picks, vname)
  File ".../variation_portfolio_builder.py", line 254, in simulate_portfolio
    adjusted = self.apply_variant_to_pick(pick, variant)
  File ".../variation_portfolio_builder.py", line 187, in apply_variant_to_pick
    base_tp = float(pick.get("targetPrice", pick.get("target_price", pick.get("tp", pick.get("take_profit", 0)))))
TypeError: float() argument must be a string or a real number, not 'NoneType'
##[error]Process completed with exit code 1.
```

Job conclusion for the same run: **success**. So: a step raised, GitHub logged `##[error]`, and the
workflow reported green.

## 2. Root cause is a one-line Python trap, not a data problem

`dict.get(k, default)` returns the default only when the key is **absent**. These picks carry
`targetPrice` (or `tp`) with value `None`, so `float(None)` raises. The function already handles the
zero case two lines later (`if entry <= 0: return None`, `base_tp > 0 else entry * 0.03`), so the
intended semantics are "missing or unusable → 0". `entryPrice` (line 186), `stopPrice` (188),
`max_hold` (213) and `confidence` (168, then `confidence > 1` at 176) carry the same trap.

## 3. Why the run stayed green

`.github/workflows/multi-asset-scanner.yml` puts `continue-on-error: true` on **all six** steps:

| step | name |
|---|---|
| 1a | Run multi-asset copytrader scraper |
| 1b | Run CTA strategy replicator |
| 2 | Score all multi-asset strategies |
| 3 | Build variation portfolios |
| 4 | Bridge merge multi-asset + CTA picks |
| 5 | Quality monitor validate non-crypto pick quality |

There is no final aggregate step that fails when any of them failed, and the only `exit 1`-adjacent
line in the file is the `::warning::` in the git rebase retry. Steps 1a and 1b being best-effort is
defensible (external scrapers); steps 2-5 are the product and their failure is not optional.

## 4. Consequence, stated plainly

Step 4 merges whatever step 3 produced. With step 3 crashed, step 4 merged a partial or empty
variant set and step 11 (`Commit and push changes`) committed it. The commit step is also green, so
the corpus has no way to distinguish "31 variants computed" from "0 variants computed, builder
raised". That is a MASKED verdict by the corpus's own definition.

## 5. Fix proposal (kanban t_8f5d7bf5)

1. `variation_portfolio_builder.py::apply_variant_to_pick` — first-non-None helper for
   entry/target/stop/max_hold/confidence; the existing `<= 0` fallbacks stay, so only the raising
   path changes.
2. `.github/workflows/multi-asset-scanner.yml` — keep `continue-on-error` on 1a/1b; drop it on 2-5,
   or add a final step that fails when any of 2-5 reported failure.
3. Not a fix: lowering a threshold, or catching the TypeError around the whole variant loop (that
   would silently skip every variant and leave the same empty commit).

## 6. Corpus correction

`meta.json`: verdict GREEN_VERIFIED → **MASKED**, `verdict_note` carries run 48401610974, the
TypeError line and the card id. Green here means "the YAML cannot fail", not "the pipeline worked".
