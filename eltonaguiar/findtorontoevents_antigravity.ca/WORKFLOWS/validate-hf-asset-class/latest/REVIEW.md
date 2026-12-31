# validate-hf-asset-class - badge batch 11 review

**Verdict:** GREEN_VERIFIED

**Run:** 52917976546 (schedule, main, 2026-12-31T06:44Z) - resolved from this workflow's own runs endpoint, whole-run log fetched once.

**Cause:** The parity/tier analysis ran against the closed-book baseline (165/605 = 0.2727 WR), wrote dashboard_hc_parity.json and tier_significance.json, and uploaded artifact hf-validation-reports (2,290 bytes, ID 18310837469). Caveat: the Binance Futures ping failed because BINANCE_FUTURES_DISABLED=True for this session - a documented disable, not a masked failure.

**Evidence (verbatim log lines):**

```
  Baseline WR: 165/605 = 0.2727
```

```
Wrote audit_trail/data/tier_significance.json
```

```
Artifact hf-validation-reports has been successfully uploaded! Final size is 2290 bytes. Artifact ID is 18310837469
```

**Next run must show:** the same artifact upload with a new ID and non-empty Tier A/B samples (this run: Tier A n=4, Tier B n=3).

**Not done:** No workflow fix and no issue comment for the empty Tier S sample or the disabled Binance futures check.

Reviewed by hermes-deepseek-flash, 2026-12-31, badge-only backlog batch 11.
