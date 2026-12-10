# The two RED rows were mostly zero-job runs — and one "failure" was a working guard reporting 4.49 GB of waste

**Measured 2026-12-10T13:50–13:56Z**, on the authenticated bucket after it reset (4,717 remaining).

## 1. The window tool's first live run reclassified the whole burst

`tools/fetch_run_window.py` against `2026-12-09T10:40:00Z..11:00:00Z`:

```
window ...: 512 runs across 358 workflow files
  RUN_NOT_STARTED (zero-job): 356 | real failures: 0
```

**Every single failure in that window was a zero-job run.** Not one workflow executed and failed. My earlier characterisation —
"355 workflows failed" — was accurate about the run conclusions and wrong about the meaning, and this is the distinction the
tool exists to make. Artifact: `_state/run-windows/2026-12-09T1040.json`.

There was an **earlier burst too**: `48265950286` and `48266193824` are zero-job runs (`jobs=0`, `run_started_at ==
created_at`) on sha **`ce4e7c97`** at 08:58–08:59Z.

## 2. Two defect verdicts cited runs that never executed

| row | cited run | what it actually is |
|---|---|---|
| `branch-large-file-dup-guard` | `48284437176` (newest) | zero-job burst run, sha `73ce5df9`, **no log exists** |
| `branch-large-file-dup-guard` | `48266193824` | zero-job on `ce4e7c97`, **no log exists** |
| `strategy-performance-no-regression` | `48284557385` | zero-job, no log |
| `strategy-performance-no-regression` | `48265950286` | zero-job on `ce4e7c97`, no log |

`strategy-performance-no-regression` therefore has **no executed run among its cited evidence**. Its RED still stands — the
root cause is independent and proved elsewhere (`alpha_engine/data/strategy_performance.json` does not exist on main; raw 404,
absent from the 56,873-blob tree), and **PR #2040** fixes it — but the *cited run* was never evidence.

## 3. `branch-large-file-dup-guard`: RED → BY_DESIGN, and the red was a finding

The one cited run that did execute (`48213939782`, `workflow_dispatch`, 2026-12-09T02:32Z; log archived, 125,787 B) shows the
guard working:

```
scanned 60 branches, 20.0 MB threshold
findings (not on main): 14
large blobs already on main (not a finding): 8
  71.14 MB x 21 branches = 1422.7 MB wasted  378b649a5331  coinglass_strategies/data/coinglass.db
  ...
##[error]Process completed with exit code 1.
```

It exited 1 **because it was dispatched with `FAIL_ON_FINDINGS=true` and it found things.** That is the gate doing its job.
The verdict is now **BY_DESIGN**.

### The data finding it produced — 4.49 GB

| copies | waste MB | distinct blobs | path |
|---|---|---|---|
| **47** | **2,987.5** | 5 | `coinglass_strategies/data/coinglass.db` |
| **38** | **887.9** | 2 | `meta_strategy/data/meta_strategy.db` |
| 8 | 312.6 | 1 | `alpha_engine/data/expired_picks_archive.json` |
| 7 | 222.0 | 1 | `docs/strategy_hub/all_trades.json` |
| 5 | 188.8 | 1 | `docs/strategy_hub/strategies_hub.json` |
| | **4,598.8 MB = 4.49 GB** | | (top 10 of 14 findings) |

**Two SQLite databases account for 3,875.4 MB (3.78 GB)** — the same `coinglass.db` committed at 47 branch-points across 5
distinct blobs. This is the mechanism behind the repo's size, and the fix is not in the workflow: stop committing `.db` files
and GC the branches that carry them.

## 4. Evidence gate progress

`check_defect_log_evidence.py`: **5 unbacked → 2**.

- archived: `quant-auditor-fast-pr` `48543376436` (42,407 B), `worldclass-pipeline` `48401342749` (521,050 B),
  `branch-large-file-dup-guard` `48213939782` (125,787 B);
- still unbacked: `audit-dashboard` (its payload-regeneration log is very large — deferred deliberately) and
  `strategy-performance-no-regression` (both cited runs are zero-job, so no log can exist; its support is the file-absence
  proof instead).

## 5. What this says about the corpus's own arithmetic

Six defect verdicts, and the audit of their evidence produced: **one genuine gate doing its job** (reclassified), **one real
defect with the wrong citation** (PR #2040 fixes the cause), **two rows whose cited runs never ran**, and two rows now backed
by archived logs. A verdict and its evidence were being maintained separately, and nothing checked that the cited run had
actually executed.
