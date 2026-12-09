# Why `protect main` has no required checks: 47 of this repo's job names are duplicated — 2026-12-09 (wakeup 93)

## The blocker
Following the conflict-marker incident, the obvious fix is "require that check on main". It cannot be done as-is,
because check names are not unique. Scanning all 444 workflow files in the corpus:

**492 jobs · 336 distinct names · 47 duplicated names**

| name | count | examples |
|---|---|---|
| `scan` | **25** | claude-gainer-ml-live, claude-gainer-short-term, coinglass-scanner, … |
| `deploy` | 20 | deploy-alpha-dashboard, deploy-battleground-ftp, deploy-bestiejob-page, … |
| `refresh` | 19 | ai-leaderboard-refresh, ai-leaderboard-refresh-2, beta-portfolio-refresh, … |
| `sync` | 8 | bt-backtest-trades-sync, bt-backtest-trades-sync-2, forward-ledger-sync |
| `track` | 8 | eq-forward-tracker, etf-forward-tracker, hoffman-tracker |
| `guard` | 5 | guard-bare-git-add, guard-ops-workflows, panel-filename-guard |

Confirmed at the API: on PR head `a208e23c` the check-runs are literally
`['Gitleaks tree + recent commits scan', 'schedule-guards', 'guard', 'guard', 'Gitleaks PR diff scan', 'scan',
'actionlint', 'scan-new-additions', 'lint-masking', 'guard', 'runs-for-real', 'actionlint']` — three `guard`s and
two `actionlint`s on one commit.

A required status check matches by **context name**. Requiring `scan` cannot say *which* of 25 workflows must pass;
requiring `guard` cannot distinguish three. This is a plausible reason the ruleset `protect main` carries only
`deletion` + `non_fast_forward` and no required checks — not a policy choice so much as an impossibility.

## What I changed
`8bad7d0256ae`: the conflict-marker job gets an explicit unique name.

```yaml
jobs:
  scan:
    name: conflict-marker-scan
```

That is the guard that would have stopped the incident from wakeup 92 (a branch carrying conflict markers spawned
99 workflow runs, all failing at YAML parse time). It was reliable — **29 of its last 30 runs green**, and the single
red was the true positive on `ce4e7c97` — but it was cosmetic because nothing required it.

**Next step, deliberately not taken yet:** add `conflict-marker-scan` to ruleset `protect main`'s required checks.
GitHub will only match once that context has reported. Since `conflict-marker-check`'s push filter is
`*.yml`-at-root, my `.github/workflows/…` edit does not itself trigger it; the first PR after this lands will report
`conflict-marker-scan`, and only then is the ruleset change safe. Requiring a context that has never reported would
block **every** merge in a repo that merges every ~2 minutes, so the sequence matters more than the speed.

## Corollary found while checking
`copy-trader-intelligence`'s 08:57Z "failure" is head `ce4e7c97` with **0 jobs** — one of the 99 phantom runs, not a
copy-trader defect. Its real runs are green (07:55 success). That is a concrete instance of the census problem:
a single bad branch push wrote a `failure` into a workflow's history that has nothing to do with that workflow.

## Recommendation beyond this file
1. **Make gate job names unique.** Any workflow intended to gate merges should have `name:` distinct from the other
   491 jobs. Without that, no required-check policy is expressible.
2. Then require, in order of value: `conflict-marker-scan`, the secret/gitleaks scans, then `actionlint`.
3. Treat `scan`/`deploy`/`refresh` duplicates as cosmetic elsewhere — they only matter where a check must be named.
