# What a green badge means on a fully-masked workflow — 2026-12-09 (wakeup 118)

`darwin-evolution` was one of my two remaining "no discoverable output" candidates from the cost review. It is resolved:
**it works, it is consumed, and its green badge still means almost nothing.**

## It does real work
Its latest cycle, `0cbb7a78f` (10:58Z), changed **8,819 insertions / 8,069 deletions across six files**:
`mape_archive.json` alone moved 14,814 lines, `gp_active_picks.json` 1,284, `ensemble_active_picks.json` 178.
Nothing in that commit is a touched timestamp.
And it is consumed: `mape_evolver` and `dna_winner_picks` both appear in the live `/audit` payload as **fresh
sources** (median age 0.2 d and 0.3 d).

## But every compute step is non-fatal
```yaml
- run: python genome/genetic_programmer.py --pop 40 --gens 10 --symbols ... || echo "GP evolution failed (non-fatal)"
- run: python genome/audit_ensemble_evolver.py --pop 30 --gens 10                      || echo "Audit ensemble failed (non-fatal)"
- run: python genome/mape_evolver.py --symbols ... --iterations 500 --initial 50        || echo "MAP-Elites failed (non-fatal)"
- run: python genome/ensemble_evolver.py --symbols ... --pop 20 --gens 8               || echo "Ensemble coevolution failed (non-fatal)"
- run: python genome/failure_evolver.py                                                || echo "Failure evolution failed (non-fatal)"
- run: python genome/revive_stale_systems.py --skip-gp --stale-days 1 ...              || echo "Stale revival failed (non-fatal)"
- run: python genome/darwin_portfolio_tracker.py                                       || echo "Portfolio update failed (non-fatal)"
```
**Seven of seven.** Every evolver can crash and the run stays green — the failure is converted into a message nobody
reads, because `|| echo` returns 0.

## The only failure signal is the commit
The final step is the one thing *not* guarded:
```yaml
git add genome/data/*.json genome/results/revival_*.json 2>/dev/null || true
git commit -m "DARWIN ENGINE: Hourly DNA evolution cycle ..."
```
So if no file changes, `git commit` exits non-zero and the run goes red. Which means, for this workflow:

> **green = "at least one JSON file changed"; it does not mean any evolver succeeded.**

That also explains its 0.0 % failure rate: the seven things that can fail are masked, and the one thing that can turn
the run red is a no-change condition that never occurs while the archive churns.

## Why this matters beyond one workflow
The corpus ranks by failure rate, and a structure like this **cannot produce a failure rate**. Its 192 runs and 0.0 %
failure are not evidence of health; they are a property of the masking. Any workflow whose compute steps are all
`|| echo` belongs in a separate "unfalsifiable" class — it should not be counted as green *or* as passing, because the
badge cannot distinguish its two states.

## Correction to my own cost report
`darwin-evolution` was listed as a "candidate — no discoverable output path". That was wrong twice over: its output
is `genome/data/*.json` (real, diff-verified, hourly) and two of those files feed the payload as fresh sources. The
remaining candidate from that list is `qa-market-validation` alone.

## Rules this adds
- *A workflow that cannot fail cannot be ranked by failure rate.* Classify all-masked workflows separately before
  computing estate-wide health.
- *`|| echo "non-fatal"` is a silent failure by construction* — it converts a crash into exit 0. If a step is truly
  optional, say so once at the job level with `continue-on-error: true`, where the runner records it; do not launder
  every step individually.

Pending validations unchanged: `e2e59c6995` (the generator reads `audit_dashboard/template.html` at
`audit_trail/dashboard_generator.py:19070` — confirmed — but no build has run since the commit), `1374a925f9`
(no `ai-model-portfolios-daily` run), `abcf363af2` (next copy-trader run).
