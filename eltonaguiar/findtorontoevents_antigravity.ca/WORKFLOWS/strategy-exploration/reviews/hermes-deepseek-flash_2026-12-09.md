# Review: strategy-exploration

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48301777551 (#149, schedule, main, 2026-12-09T12:27Z)
**Verdict: RED - the index-only push path exhausted itself**

## Evidence
    index-only attempt 4 lost the race to main — retrying from a fresh base
    backing off 24s (base=24 jitter=0 budget_left=836s)...
    ERROR: All 4 index-only push attempts failed
    ##[error]Process completed with exit code 1.
    ##[error]hub not regenerated::strategies_hub.json was not rewritten this run ...

## Reading
This slug is the one that already uses `SAFE_COMMIT_INDEX_ONLY`, so the mitigation was in place and still lost: four
index-only attempts, a fresh base each time, 836s of budget left, and main kept moving underneath it. The failure is
back-pressure from the fleet's commit rate, not a bad workflow - but the outcome is a RED with the hub regen aborted,
which means `strategies_hub.json` did not advance this cycle.

Also present: a panel-freshness guard (`regen moved a row's latest exit backwards; previous hub kept`) that correctly
refused to publish a regressed panel.

## Recommendation (owner)
1. Raise the attempt count OR give this job a wider budget window; 4 attempts at ~24s backoff is thin against a branch
   that takes ~1 commit per 40s.
2. Serialise the hub regen behind a concurrency group so it stops competing with data bots for main.
