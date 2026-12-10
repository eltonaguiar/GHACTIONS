# The model-freshness watchdog has been reporting every artifact as brand new — and I had one count wrong

**Measured 2026-12-10T17:58:49Z**. Two findings, one of them a correction to my own earlier report.

## I said `FEATURES` declares 39. It declares 37.

Earlier this arc I wrote that the four counts were champion **8**, health monitor **32**, runtime **37**, `FEATURES` **39**. I took
the 39 from an in-file comment at `ml_ranker.py` ~2515 ("feat has full FEATURES length (39)") and repeated it in two reports and a
meta note.

Parsing the actual list at `alpha_engine/ml_ranker.py:344` gives **37 entries**. So the comment is stale and my count was wrong.
The corrected picture:

| source | count |
|---|---|
| champion `rf_model.pkl` scaler | **8** |
| `feature_health_report.json` `total_features` | 32 |
| runtime vector at inference | **37** |
| `MLSignalRanker.FEATURES` (parsed) | **37** |

Runtime equals declared, which is why the guard at ~2518 passes and the failure surfaces later, at the scaler. **The mismatch is
one thing, not two: the persisted champion is an 8-feature model.**

## The watchdog that should have caught it cannot fail

`ml-staleness-watchdog` run `48559097089` (schedule, success), 2026-12-10T13:41:46Z:

```
[OK ] alpha_engine/data/rf_model.pkl        age=0.00d    source=mtime
Summary: 10 fresh, 0 stale, 2 missing, 0 skipped
```

`source=mtime` is the whole story: `actions/checkout` writes every tracked file at **checkout time**, so `st_mtime` is "now" for
every artifact and `age` is 0.00 days for all of them. `10 fresh, 0 stale` is therefore a constant, not a measurement — and the
workflow also runs with `--warn-only`, so it exits 0 twice over.

Three monitors, three ways of not measuring:

| monitor | why it cannot report the truth |
|---|---|
| `feature_health` | `UnboundLocalError('btc_trend')` on every short pick → report frozen at 2026-05-27 (PR #2092) |
| `ml_health_monitor` | reads a field name the report does not write, so `features_online` is always 0 (PR #2091) |
| `assert_model_freshness` | ages artifacts by checkout mtime, so every artifact is 0.00d old |

## Shipped: PR #2094

Age an artifact by **its last commit** (`git log -1 --format=%ct -- <path>`) and label the source `git`; fall back to mtime only
for an untracked local build. `tests/test_assert_model_freshness_git_age.py`, 5 cases using real `git init` and backdated commits:
**`Ran 5 tests ... OK`** on the branch, **`FAILED (failures=2)`** on unpatched main with `AssertionError: 'mtime' != 'git'` and
`AssertionError: 0 == 0.0 within 2 places`.

It does **not** flip `--warn-only` — the workflow header names three preconditions for that, and making the numbers true is the
prerequisite.

## What the next watchdog run must show

`[LOW ] alpha_engine/data/rf_model.pkl age=<real>d source=git` and a **non-zero `stale` count**. That is the moment retraining or
a documented skip-condition gets forced — which is what should have happened months ago.

## Rule

**A freshness gate that reads mtime is measuring the checkout, not the artifact.** In CI, every tracked file is new.
