# Two of three ML-gate PRs merged, and I shipped a 34 KB deletion that CI caught

**Measured 2026-12-10T20:28:25Z**.

## Merged

| PR | what it fixes | state on `main` |
|---|---|---|
| **#2091** | `ml_health_monitor` read `features_online`/`active_features`; the report writes `alive_features`; plus a stale-report guard | **merged** — `report_stale` and the `alive_features` fallback are present in `alpha_engine/ml_health_monitor.py` |
| **#2094** | `assert_model_freshness` aged artifacts by checkout mtime, so every one was 0.00d | **merged** — 11 checks, none failing |

## My own error, and what caught it

PR #2092's first commit wrote the **wrong blob** into `alpha_engine/feature_health.py`: 16,626 bytes belonging to a different
module, which removed `_extract_ml_features` and every other function — a 34 KB deletion dressed as a one-line hoist.

`CI Tests` caught it with the line that should have been mine to produce:

```
AttributeError: module 'feature_health' has no attribute '_extract_ml_features'
```

That is exactly the failure mode I spent this arc documenting in other people's code, produced by me: I trusted a temp filename
instead of asserting the content. The branch is now fixed (**51,298 B** vs main's 50,675 B, function present, hoist present) and
the write is guarded by three checks that would each have stopped the bad commit:

1. the patched text must still contain `def _extract_ml_features`
2. it must contain the hoist marker
3. it must be **≥99% of the source's size** — a one-line edit that loses 68% of a file is refused outright

`Ran 6 tests ... OK` was re-run against the rebuilt file before the corrected write. A comment on PR #2092 records the error.

## What is still open

- **#2092** is re-running its 13 checks on the corrected sha `890eea78`; no failures yet at the time of writing.
- The **ranker** still scores nothing: champion `rf_model.pkl` expects 8 features, runtime builds 37 (`FEATURES` is 37, parsed —
  my earlier "39" was a stale comment).
- The **next `alpha-engine-live` run (18:25Z)** is the first that can print `[FEATURE HEALTH] Score=…` instead of
  `Report failed (non-fatal)` — **only if #2092 merges first**. If it does not, expect the same frozen report one more cycle, and
  that is worth saying plainly rather than calling the chain fixed.
- The **next watchdog run (13:35Z daily)** is the first whose staleness numbers come from git rather than the checkout.

## Rule

**Assert the content, not the filename.** A guarded write (`contains X`, `size ≥ N% of source`) costs two lines and would have
prevented a 34 KB deletion; "I saved it to a temp file" is not a guard.
