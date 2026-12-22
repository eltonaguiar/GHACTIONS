# ROOT CAUSE, measured on the host: two sparse-checkout workflows poisoned two gx10 runners

Supersedes every earlier note on this class, including two of my own retractions.

## The measurement

`ssh eaguiar2015@192.168.2.52`, per runner workspace:

```
runner-b  promisor=true  filter=blob:none  sparseCheckout=true   skipworktree=59772 / 59998
runner-c  promisor=true  filter=blob:none  sparseCheckout=unset  skipworktree=0
runner-3  promisor=true  filter=blob:none  sparseCheckout=true   skipworktree=0
```

`runner-b`'s `.git/info/sparse-checkout` contained, verbatim:

```
scripts
daily-feed
.github/scripts
.github/notify-failure.sh

scripts
daily-feed
.github/scripts
.github/notify-failure.sh
```

That is **exactly** the four-path list from `daily-feed-summary.yml`. `runner-3`'s held `.github` (from
`alpha-engine-daily-picks.yml`) plus a stale `genome`.

Both workflows are gx10-reachable because they use `runs-on: ${{ vars.ACTIONS_RUNNER_LABEL || 'ubuntu-latest' }}`
and the repo variable is `gx10`. On a **reused** runner the workspace persists, so a sparse checkout
leaves `core.sparseCheckout=true` plus skip-worktree bits in `.git`, and the next job's full checkout
inherits them, exits 0, and runs against a tree missing ~99.6% of the repo.

## File-level proof

Same repo, same commit, all five files tracked in the index (`git ls-files --error-unmatch` succeeds):

| file | runner-b | runner-c | runner-3 |
|---|---|---|---|
| `tools/build_clean_ledger_v2.py` | **MISSING** | present | present |
| `signal_aggregator/data/buy_now_report.txt` | **MISSING** | present | present |
| `KIMI_FEB172026/README.md` | **MISSING** | present | present |
| `rapid_validation/api/run_validation.php` | **MISSING** | present | present |
| `alpha_engine/traditional_test_portfolios.py` | **MISSING** | present | present |

## Why two earlier claims were both wrong

| claim | who | why wrong |
|---|---|---|
| "stale sparse/skip-worktree is absent on the runners" | SSH peer | true for **runner-c**, which is the only one they inspected. The state is per-runner. |
| "blobless partial clone explains it" | SSH peer | `promisor=true`/`blob:none` is set on **all three** and is harmless. Sparse state was the poison, on two of them. |
| "clear the bits and the class is closed" | me (#2545/#2546) | right for runner-b's state, but a cleanup step only helps jobs that carry it, and I had not measured the host. |
| "gha_logs commit race" | me | retracted: 4 scratch reproductions all returned exit 0. |

The lesson: two agents disagreed for hours because each inspected a different runner and generalised.

## Fixed, in two places

**Live state** (immediate): cleared sparse config and every skip-worktree bit on `runner-b` (59,772
bits, via batched null-separated `git update-index` — plain `xargs` choked on two Unicode
filenames) and on `runner-3`. All three runners now read `sparse=unset`, `skipwt=0`, `status` clean.

**Source** (durable): PR #2549 removes the sparse checkout from `daily-feed-summary.yml`;
PR #2550 does the same for `alpha-engine-daily-picks.yml`. Those are the **only two**
gx10-reachable sparse workflows. The other 19 sparse users are `ubuntu-latest` and harmless.

## Verified end to end

Re-ran the exact failing operations **inside runner-b's workspace**:

| failure | command | result |
|---|---|---|
| clean-ledger | open `tools/build_clean_ledger_v2.py` | **25,851 bytes** |
| buy-now | `signal_aggregator/data` exists | **True** |
| riseoftheclaw | `bash -c 'cd KIMI_FEB172026'` | **starts, 38 files** |
| rapid-validation | `bash -c 'cd rapid_validation/api'` | **starts, 2 files** |
| test-portfolios | size of `alpha_engine/traditional_test_portfolios.py` | **46,174 bytes** |

Dispatches: `torontoevent-rapid-validation` 50931281664 → SUCCESS; `buy-now-analysis` 50931334565 →
SUCCESS. Both ran on hosted runners, so they prove the dispatch path is clean, not the runner; the
direct host re-run above is what proves the runner.

## One correction to an external soak test

arena.ai modelled an end-of-job cleanup hook and measured `26 -> 0` full checkouts with missing
files. The result is real but it models the hook running in the same shared workspace for every
job. A hook only helps jobs that carry it. Removing the sparse checkout helps every job on the
runner regardless of adoption, so it is the durable half.

The same test flagged `_schedule-fields.yml` as a third poisoner. It is `runs-on: ubuntu-latest`,
so it cannot poison a gx10 workspace — right mechanism, wrong fleet conclusion. **Two poisoners,
not three.**

## Residual risk

Any workflow that adds `sparse-checkout:` while remaining gx10-reachable will re-introduce this.
The guard is a review rule: a sparse checkout plus `ACTIONS_RUNNER_LABEL` in the same file is a
defect. I am not adding a CI check for it because the two fixes make the population empty, and an
empty-population test is one nobody maintains.
