# multi-asset-scanner.yml — GREEN_VERIFIED (verified post-merge, two defects fixed)

**Workflow:** `multi-asset-scanner.yml` (cron `14/30 * * * *`, 48 runs/day)
**Reviewed:** 2026-12-10T02:10Z by hermes-deepseek-flash
**Verdict:** GREEN_VERIFIED — **verified post-merge**, run **48454058935** on `main` (sha `bcb14c95`)
**Supersedes the MASKED verdict**, which was wrong on the mechanism (see below).

## First: the MASKED verdict was wrong

Every scan step carries `continue-on-error: true`, which reads like masking. It is not: step 6
("Fail if any scanner step failed") reads `steps.<id>.outcome` — the **pre-mask** result — and exits 1 naming the failed
steps. Proven by the two failures immediately before this review:

```
run 48451988614  2026-12-10T01:52  FAILED step: Fail if any scanner step failed
                  ##[error]multi-asset scan steps failed: portfolio
run 48448383876  2026-12-10T01:26  FAILED step: Fail if any scanner step failed
```

The masking pattern here is the correct one: continue so the pipeline finishes, then fail the job. The verdict was
reading the YAML instead of the runs.

## Second: it was failing for a real reason, now fixed

Step 3 (`variation_portfolio_builder.py`) died while building the **first** variant:

```
line 176, in apply_variant_to_pick
    if confidence > 1:
TypeError: '>' not supported between instances of 'NoneType' and 'int'
Building 5 portfolio variants from 105 picks...
##[error]Process completed with exit code 1.
```

Root cause: `dict.get("confidence", fallback)` returns a **stored `None`** when the key exists, so the fallback never
applied. One pick with `"confidence": null` destroyed the whole run's output. PR **#1862** (merged `c80957b8`) makes a
null fall through `confidence` → `score` → `ml_score` → `0.5` with a guarded `float()`, and routes prices through a
helper that skips null keys. Before/after on the same input: `origin/main` raises the exact CI `TypeError`; the branch
returns cleanly across 15 (pick, variant) pairs.

## Third: the commit step could not fail

The push loop ended `bash safe_push.sh && break … sleep … done` — so after five failed pushes the loop's status was the
last `sleep`, i.e. **0**, and the step went green with `alpha_engine/data` and `copy_trader_intel/data` never pushed.
PR **#1861** (merged `bcb14c95`) adds a `pushed` flag and `exit 1`. Negative test with an always-failing push: old loop
**rc 0**, new loop **rc 1**.

## Evidence from the post-merge run

Run **48454058935** (main, `bcb14c95`): all 15 steps success, including **Commit and push changes** — skipped in the
pre-fix failure. Step 3 now builds every variant:

```
Building 5 portfolio variants from 115 picks...
  Building variant: conservative... accepted=27
  Building variant: moderate...     accepted=46
  Building variant: aggressive...   accepted=48
  Building variant: scalper...      accepted=105
  Building variant: swing...        accepted=18
```

## What this does not claim

Not that the portfolios are profitable. `accepted=N` is how many picks passed the variant's confidence gate, not a
performance measure. The closed book (N=3,500, mean −0.311%) is the corpus's measure of that, and it is separate.

## Next run must show

The same five variants with the commit step green. If any step fails, step 6 must name it and the job must go red — the
behaviour this review verified.
