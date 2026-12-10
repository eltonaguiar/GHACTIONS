# Root cause of the oldest unbroken failure: the gate reads a file that is not in the repo

**Diagnosed 2026-12-10T13:36Z with zero API quota** (raw.githubusercontent + the per-IP tree call).

`strategy-performance-no-regression` has **not passed since 2026-05-27** (`26535883689`), with failures on every run since
(`48284557385`, `48265950286`, …). The corpus carried it as RED without a mechanism.

## The mechanism

The gate compares `alpha_engine/data/strategy_performance.json` between the PR base and head:

```python
          try:
              with open(path, "r", encoding="utf-8") as f:
                  cur = len(json.load(f))
          except Exception as e:
              print(f"ERROR reading PR-head file: {e!r}")
              sys.exit(1)
```

**That file does not exist on `main`.** Checked two ways:
- `raw.githubusercontent.com/.../main/alpha_engine/data/strategy_performance.json` → **HTTP 404**;
- the full tree (`git/trees/main?recursive=1`, 56,873 blobs, `truncated: false`) contains **no path matching
  `strategy_performance`** except four tools/tests: `analyze_strategy_performance.py`, `tools/prune_strategy_performance.py`,
  `tools/sync_strategy_performance.py`, `tests/test_prune_strategy_performance.py`.

So `open()` raises `FileNotFoundError` on every run, the `except Exception` prints `ERROR reading PR-head file` and exits 1.
The workflow has been failing for seven months for a reason that has nothing to do with any PR.

## Why this is a bug and not a policy

The gate's own base-side reader already tolerates absence — `count_at()` wraps `git show` in `try/except CalledProcessError`
and returns `None`, which collapses to `threshold = max(0, floor) = 5`. The asymmetry is the defect: **absence at the base is
"no data"; absence at the head is a hard crash.** A file that is generated and gitignored (the same pattern as the dashboard
payload) will *always* be absent from a clean checkout.

## The fix (staged, not yet pushed)

```python
          except FileNotFoundError:
              print(f"::notice::{path} is absent from this checkout - the file is no longer tracked on "
                    f"main (generated/gitignored), so there is nothing to compare and no regression to "
                    f"report. The guard still enforces the floor whenever the file exists.")
              sys.exit(0)
          except Exception as e:
              print(f"ERROR reading PR-head file: {e!r}")
              sys.exit(1)
```

Only `FileNotFoundError` is tolerated. A **corrupt** JSON file still exits 1 — the guard keeps its teeth for the case it was
written for (a writer that replaces instead of upserts, which is what PR #257/#258 was about).

Verified before staging: the file parses as YAML (`jobs: [check]`, 3 steps) and the **53-line heredoc compiles**.

**Pushed next cycle** — branch + PR need the authenticated API, still 0/5,000 until 13:48:07Z.

## The judgement this changes

Two of the three RED rows are **gates**, and a red gate is not automatically a broken workflow — for
`strategy-performance-no-regression` the red was real but the *cause* was a missing input, not a detected regression. The
corpus needs to distinguish "the gate found the thing it looks for" from "the gate could not run", because only the second is
a workflow defect. `branch-large-file-dup-guard` has the opposite shape: its fail-on-findings step is gated by
`FAIL_ON_FINDINGS`, which is `'false'` for scheduled runs, so its red must come from the scan step itself (log needed, quota
still exhausted).
