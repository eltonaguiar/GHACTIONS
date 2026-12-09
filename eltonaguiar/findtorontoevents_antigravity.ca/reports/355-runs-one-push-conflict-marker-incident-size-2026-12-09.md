# 355 workflow runs, one push, four minutes: the exact size of the conflict-marker incident — 2026-12-09 (wakeup 94)

## The number
`gh api repos/…/actions/runs?branch=fix/ml-retrain-requirements-pin` returns **355 runs**, and every one:

| property | value |
|---|---|
| head sha | **`ce4e7c97`** — one commit, one attempt each |
| conclusions | **355 failure / 0 anything else** |
| distinct workflows | **355** (one run per workflow) |
| created | 2026-12-09T08:57:39Z → 09:01:58Z — **4 min 19 s** |
| mean duration | **0.009 min** (0.5 s); 99 of 100 sampled under 0.1 min |

Not 99, and not spread over an hour: **a single push of one branch produced 355 runs in four minutes, all failing at YAML parse.**

## Why 355
That branch's `.github/workflows/` tree is riddled with conflict markers from a bad merge. Sampling eight of its workflow files at `ce4e7c97`:

```
MARKERS line=42 .github/workflows/mutation-lifecycle-runner.yml
MARKERS line=89 .github/workflows/meme-scanner.yml
MARKERS line=11 .github/workflows/smart-money-tracker.yml
MARKERS line=17 .github/workflows/money-ready-snapshot.yml
MARKERS line=25 .github/workflows/dna-mutation-cycle.yml
MARKERS line=13 .github/workflows/strategy-perf-by-class-rebuild.yml
MARKERS line=48 .github/workflows/etf-bond-scanner.yml
MARKERS line=45 .github/workflows/peer-claim-verification.yml
8/8 carry conflict markers
```

Marker lines range 11–89, i.e. the corruption is spread through the files, not one inserted block. A single file I read in full — `portfolio-tracker.yml` — shows the union of `<<<<<<< HEAD`, a nested `<<<<<<< HEAD`, `=======`, `>>>>>>> origin/main` at line 26, and GitHub's run page reports exactly *"You have an error in your yaml syntax on line 26"*.

So the branch has ~355 unparseable workflow definitions, and GitHub created one run per definition, each failing before a runner was assigned. That is why no log exists for any of them: **there is nothing to log.**

## Why this matters for every number in this corpus
These 355 failures are attributed to **355 different workflows**. Whatever the page, the sweep, or any per-workflow fail% says about today, it includes a spurious failure for most of the repo's active workflows, all from one branch that never touched `main`.

Concretely, from the data already collected:
- `copy-trader-intelligence`'s 08:57Z "failure" is this — head `ce4e7c97`, 0 jobs. Its real runs are green.
- `ci-tests`' `48266207283` "failure" is this — 0 jobs, no log.
- `mysql-trading-sync`'s 08:58Z "failure" is this.
- The `failure + 0 jobs` class I recommended excluding (wakeup 90) is **not rare** — it is 355 runs in one incident.

**Any fail% computed from run conclusions on 2026-12-09 must subtract `failure + 0 jobs`, and any "RED" verdict dated today must be re-derived from a run that actually executed.** The corpus rule "a green badge is not evidence" needs its mirror: *a red badge with no job is not a failure.*

## What would have prevented it
1. **`conflict-marker-scan` required** — staged in `8bad7d0256ae` (unique check name). It ran and failed correctly on this head (`48266322546`), but nothing required it, and it only guards merges to main, not branch pushes.
2. **A pre-push or pre-merge check in the branch's own CI** — the guard already runs on `pull_request`; the failure mode here is a branch that was pushed without a PR passing.
3. **`branches: [main]` on push triggers** — I explicitly do not recommend this yet: `portfolio-tracker.yml` has *no* push trigger at that sha and still got a push run, so the trigger evaluation for non-default branches is not understood well enough to bound the blast radius that way.

## For the branch owner
`fix/ml-retrain-requirements-pin` is ahead 12 / behind 100 and its workflows directory is corrupt. It needs `git checkout origin/main -- .github/workflows/` (or a rebase with the markers resolved) before another push, otherwise the next push buys another 355 runs and another 355 phantom failures.


## Precision correction (same cycle, from the full 355-row set)
Two figures in the body above came from a 100-row page and are slightly off for the full set:

| figure | in body | full 355 rows |
|---|---|---|
| mean duration | 0.009 min | **0.0025 min** (0.15 s) |
| under 0.1 min | "99 of 100 sampled" | **354 of 355** |

One run took **0.90 min** — `.github/workflows/prereg-denominator-guard.yml` — the only one that got far enough to
be measured rather than failing at queue time. Median is 0.0000 min.

The full machine-readable set, with per-run durations and a 10-run jobs=0 verification, is at
`data/phantom-runs-2026-12-09.json` (355 rows, 113,917 B): subtract those ids from any per-workflow fail% for
2026-12-09.
