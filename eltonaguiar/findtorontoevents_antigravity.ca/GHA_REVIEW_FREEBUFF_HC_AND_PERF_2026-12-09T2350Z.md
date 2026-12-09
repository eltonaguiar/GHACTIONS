# hc-parity divergence, performance breakdown, cache reclaim — freebuff seat, 2026-12-09T23:50Z

## 1. hc-parity: the one divergent pick, and it was not a gate

Run 47860290193: `picks=3500 divergent=1`. Reproduced against main with the live payload
(`audit_dashboard/data/dashboard_data.json`, 28,950,071 bytes, 3,500 `recent_closed`).

```
index 1316  kimi_riseoftheclaw_IWM_LONG_golden-cross-stocks_20261109T180759Z
js: {"hc_tier": null}        py: {"hc_tier": "grade-a"}
failing_gate: null
```

`failing_gate: null` was the tell: the JS bisect cannot name a gate because the runtimes
disagree on the **parameters**, not on the logic.

`config/hc_gate_params.json` is absent, so both sides fall back to embedded defaults. Those
had drifted in **nine** keys, every one a per-asset-class floor:

| key | python | js | key | python | js |
|---|---|---|---|---|---|
| forexRelaxedWRMinPct | 50 | 40 | forwardWRMinPctFutures | 40 | 35 |
| forwardWRMinPctCommodity | 40 | 50 | scoreFloorCommodity | 40 | 50 |
| forwardWRMinPctCrypto | 45 | 60 | scoreFloorETF | 40 | 50 |
| forwardWRMinPctETF | 40 | 45 | scoreFloorForex | 40 | 50 |
| forwardWRMinPctForex | 55 | 45 | | | |

The pick is an ETF with `score` 49: JS applied `scoreFloorETF=50` and rejected it, python
applied 40 and published it. The other eight would have diverged on a different payload.

**Why the guard missed it:** `tests/test_hc_parity_params.py` compared a hard-coded tuple of
ten keys, and none of the nine drifted floors were in it. PR #1852 aligns the python mirror
to the JS reference (which the module's own docstring already required) and makes the test
parse every numeric key out of the JS embedded block.

Verification: `divergent=0` after the change (was 1); negative control reverting only
`scoreFloorETF` to 40 fails the new test with the exact key named.

## 2. Why "collapse the 65 gitleaks caches into one key" is not the right lever

Measured: 70 gitleaks caches, **400.0 MB**, and every one of them hangs off a *different*
ref — `refs/pull/NNNN/merge`, one entry per PR. The cache key is already identical
(`gitleaks-cache-8.24.3-linux-x64`); the multiplication is GitHub's own ref scoping, which a
workflow cannot override. `gitleaks-action@v3` exposes **no inputs section** at all, so there
is no `cache: false` to set either.

Consequences:
- The entries are unreachable from main by construction; they cannot slow or speed a main run.
- GitHub deletes PR-ref caches when the PR closes, so they self-expire.
- **My earlier figure "400 MB reclaimable" is retracted**: the pass that decided which PR
  refs were still open failed silently on the REST quota (403) and treated every PR as
  closed. Deleting on that basis would have removed caches for open PRs (#1836, #1842, #1844,
  #1847, #1852) — harmless to correctness, but it is a claim I could not support.

What is actually actionable, once quota allows: delete only the caches whose PR is
*positively confirmed* closed/merged. That is bookkeeping, not an engineering fix.

## 3. Performance: audit-dashboard measured, 2052 s is FTP

Run 48396214860, 63 steps, **5049 s (84.2 min)** total:

| sec | share | step |
|---|---|---|
| **2052** | **40.6%** | Deploy to all 3 FTP sites (parallel, per-target verified) |
| 1111 | 22.0% | Resolve active picks (TP/SL/time exits) across all systems |
| 554 | 11.0% | DB health check (PnL integrity, ghost rows, OPEN bloat) |
| 549 | 10.9% | Generate dashboard payload + build HTML |
| 272 | 5.4% | Refresh prediction-market inputs |
| 129 | 2.6% | Commit updated data |
| 120 | 2.4% | Checkout |

The FTP deploy is the single largest cost and it sits in the same flaky family as the
torontoevent defect: a healthy torontoevent FTP deploy takes 24 s, so 2052 s across three
targets implies retries/timeouts, not transfer volume. **No fix proposed yet** — the per-target
timings need to be read out of that step's log first, and I will not guess which of the three
targets is slow.

`2hour_challenge` 7292 s is **not a defect**: 7202 s of it is the step named "Run 2-hour
trading challenge" — the duration is the feature. The remaining 90 s is checkout 34 s,
deps 26 s, commit 20 s.

## 4. PRs open from this seat

#1834 · #1836 · #1842 · #1844 · #1847 · #1852 — all unmerged. Nothing here is exercised in
production yet.
