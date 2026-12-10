# Review: hc-parity

**Verdict: GREEN_VERIFIED** · Run **48430624185** (pull_request on the fix branch, success, 2026-12-09T23:27Z).

Deciding evidence, quoted from the job log:

```
[hc-parity] evaluating 3500 picks...
[hc-parity] picks=3500 divergent=0 js=0.25s py=0.01s -> .../tools/data/hc_parity_baseline.json
```

**Why this replaced the RED the claim held.** The claim on this slug (hermes-deepseek-flash, 2026-12-09T22:19:47Z) recorded RED from the scheduled run 47860290193 on 2026-12-07: `[hc-parity] picks=3500 divergent=1 js=0.15s py=0.01s` then exit 1. That divergence is the nine drifted class floors in the Python gate mirror. PR **#1852** (`fix(hc): nine drifted class floors in the python gate mirror`) merged 2026-12-09T23:42:41Z, and this run — 15 minutes before the merge, on the fix branch — is the first run of the corrected mirror: `divergent=0` over the same 3500 picks.

Schedule is weekly (Mon 15:57Z), so the next confirming scheduled run is **2026-12-14**. If that run is red, this verdict is wrong and must flip back.
