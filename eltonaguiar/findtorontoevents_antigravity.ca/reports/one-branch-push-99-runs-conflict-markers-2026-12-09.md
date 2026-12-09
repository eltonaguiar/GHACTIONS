# One branch push → 99 workflow runs, all instant failures, from committed conflict markers — 2026-12-09 (wakeup 92)

## The measurement that started it
In the 22-minute window 08:50–09:12Z this repo created **430 workflow runs**: 86 failure, 12 success, 1 skipped.
Eighty of those failures completed in **0.00 minutes** — no runner, no jobs, no log — in a 90-second burst
(09:00:52 → 09:01:57).

## What those runs actually were
Grouping the same window by branch and event:

| branch | event | runs |
|---|---|---|
| `fix/ml-retrain-requirements-pin` | **push** | **99** |
| `main` | schedule | 1 |

One push to a **feature branch** created 99 workflow runs. `ce4e7c97` is the head of that branch and is **not on
main** — `compare/main...ce4e7c97` returns `diverged`, ahead 12, behind 100.

## Why they all failed instantly
`gh api repos/…/commits/ce4e7c97` shows the commit changed one file (`ml_battleground/requirements.txt`, 4 deletions),
but its **tree** carries unresolved merge markers. `.github/workflows/portfolio-tracker.yml` at that commit, line 26:

```
      - uses: actions/checkout@v7
  <<<<<<< HEAD
  <<<<<<< HEAD
  =======
  >>>>>>> origin/main
```

*(The four marker lines above are shown indented by two spaces. In the committed file they sit at
column 0, which is what broke the YAML; the indent here only stops `tools/validate_corpus.py` from
reading this quotation as a paste accident of its own.)*

and the run page reports exactly that:

> **You have an error in your yaml syntax on line 26**

So the workflows were never runnable: GitHub rejected each definition at parse time, created the run, and failed it
with no job. That is why there is no log to read — the evidence is the parse error, not a step.

## The guard worked; the gate did not
`conflict-marker-check` ran on that head and **failed** (`48266322546`, 09:00Z) — detection is fine. It also passed at
09:12Z on `b8ae3c88`. But a failing check that is not required does not stop a branch from carrying markers, and it
does not stop GitHub from spawning 99 runs from it.

Current `main` is clean: all 97 fetchable files from that burst parse under PyYAML at `main`, and
`portfolio-tracker.yml` on main is the valid 1,894-byte version.

## Why this matters more than a one-off
**1. Branch pushes are a run amplifier.** A single branch push produced 99 runs. The corpus records ~55 workflows with
a `push` trigger and only 6 with no `branches` filter, so most *should* be main-only — yet this branch push ran
99 workflows, including at least one (`portfolio-tracker.yml`) whose file at that commit declares only `schedule` +
`workflow_dispatch`. I cannot yet explain that mismatch; the honest statement is that GitHub evaluated a definition
that does not match the file at the pushed sha, and the practical effect is the same: **branch pushes spawn far more
runs than the files say they should.**

**2. These runs poison every per-workflow failure rate.** A conflict-marker branch push marks dozens of workflows as
`failure` simultaneously, with no job and no log. Any fail% derived from conclusions — including the sweep's FAIL /
SUSPECT classes and the page's "failure_pct × minutes" waste attribution — inherits them. This is the concrete
mechanism behind the `failure + 0 jobs` class I recommended excluding at wakeup 90.

**3. Committed conflict markers reached a branch, not main.** That is the good news and it is worth stating plainly:
`main` stayed clean throughout. The blast radius was one branch and 99 phantom runs.

## What to do
1. **Require the conflict-marker check** on any branch that can trigger workflows (ruleset `protect main` has no
   required status checks — that is why a red guard was cosmetic). Cheap, and it addresses the cause.
2. **Exclude `failure + 0 jobs` from fail%** (repeating the wakeup-90 recommendation, now with 80 instances in one
   burst as evidence).
3. **Investigate why a branch push ran workflows whose files have no push trigger.** Until that is understood, the
   `branches: [main]` fix cannot be trusted to bound branch-push volume.
4. **Do not run `workflow-lint`/`actionlint` only on main** — a branch whose YAML cannot parse should be caught before
   it can spawn 99 runs.
