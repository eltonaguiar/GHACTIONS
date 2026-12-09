# Non-scheduled workflows: measured census, and the most-run workflow was a provable no-op on PRs — 2026-12-09 (wakeup 63)

Every number here is measured from the GitHub API on 2026-12-09 between 07:16Z and 07:30Z,
window `created >= 2026-12-02T00:00:00Z` (7 days). One call per active workflow
(`/actions/workflows/{id}/runs?created=...&per_page=1`, using `total_count`): **385 calls, 0 failures.**

## The denominator moved
Live: **434 workflows — 385 active, 49 `disabled_manually`.** The corpus page still publishes
400 active / 19 disabled / 23 not-in-Actions. That is a stale denominator by 15 active and 30 disabled,
and every percentage on the page is computed against it.

## Workload split (385 active)
| runs in 7d | workflows |
|---|---|
| 0 | 21 |
| 1–3 | 35 |
| 4–20 | 123 |
| > 20 | 206 |

Latest-run event: `schedule` 300, `pull_request` 19, `push` 21, `workflow_dispatch` 16,
`workflow_run` 5, `dynamic` 3, none 21.

## Top of the table — 11 workflows carry most of the load
| workflow | runs/7d | ≈/day | trigger |
|---|---|---|---|
| **No stale DB passwords** | **1,159** | 166 | pull_request |
| Workflow lint (actionlint) | 1,062 | 152 | push |
| Protected Path Guard | 1,000 | 143 | pull_request |
| Deploy Competition to Live Site | 961 | 137 | workflow_run |
| CI Tests | 941 | 134 | pull_request |
| CI | 928 | 133 | push |
| Conflict Marker Check | 796 | 114 | pull_request |
| Tribunal Runtime Gate | 767 | 110 | pull_request |
| Secret Scan (M-043) | 744 | 106 | pull_request |
| DB Password Leak Guard | 659 | 94 | pull_request |
| panel-filename-guard | 602 | 86 | pull_request |

Seventeen guard-class workflows together: **10,645 runs in 7 days (~1,520/day).**

## The non-scheduled set (64) classified
**One-off, 0–2 runs — 7:** `[torontoevent.net] Deploy Live Monitor APIs` (2),
`Deploy findtorontoevents.ca integrations page` (2), `guard-ops-workflows` (1),
`Secret rotation check (declared expiry)` (1), `Deploy FriendTracker` (1),
`Deploy FavCreators Frontend (/fc/)` (1), `Deploy Alpha Engine Dashboard` (1).
All concluded success. These are one-shot deploys whose trigger was a push that has passed; keeping
them enabled costs nothing while nothing matches, and the harm of deleting them is that the next
deploy of that surface has no path. **Leave them.**

**Rare, 3–10 — 14:** `UEPS Smoke Tests` (10), `BESTIEJOB page QA` (10), `Smart Money Intelligence` (9),
`World-Class Intelligence Daily Pipeline` (9), `Schema Drift Watchdog` (9), `ETF Agent` (7),
`RUNNER SMOKE TEST (temporary)` (6, self-declared temporary but running weekly),
`2hour-challenge` (6, all cancelled), `HC Evaluator Parity Test` (5), `WSL Runner Manager` (4),
`Full Suite Timing (non-blocking)` (4), `Fix Battleground Deployment` (4),
`dispatch fte-registry-changed` (3), `Queue reaper self-test` (3, deliberately cancelled).
This is the set to look at individually — several are dispatch-driven agents (Smart Money, World-Class,
ETF) that someone runs by hand, and two are self-declared temporary.

**Regular, 11–50 — 18:** Dependabot Updates (33) and Dependency Graph (16) are GitHub-managed.
`prereg-denominator-guard` (25), `ML Model Staleness Watchdog` (25), `Money-Ready Registry Gate` (24),
`Quant Auditor` (22), `Asset Class Freshness Watchdog` (18), `PHP 5.2 Compatibility Lint` (15),
`Branch Large File Duplicate Guard` (12, **failure**) — these are the working guard set.

**Hot, >50 — 25:** the table above, plus `Schedule Guard Gate` 417, `Consistency Guards` 393,
`masking-policy-lint` 389, `guard-bare-git-add` 382, `Deploy FindCryptoPairs to FTP` 377,
`F821 undefined names` 291, `pages-build-deployment` 183, `[torontoevent.net] Deploy Competition` 178,
`Strategy Exploration` 141, `Validation Gates` 95, `walkforward-gate` 88,
`Audit Frontend Manifest` 62, `Workflow PYTHONPATH Guard` 61, `hypothesis-registry-guard` 54.
None of these is a fix-only run: the counts are spread across the window, not clustered at one moment.

## The fix — `0b768be25dfe`
`no-stale-db-passwords.yml` was the single most-run workflow in the repo and its PR side was unfiltered:

```yaml
on:
  pull_request:            # no paths filter
  push:
    branches: [main]
    paths: ['**/*.py']     # already narrowed
```

The job greps `--include="*.py"` for two password patterns. **A pull request that changes no Python
file cannot change its verdict**, so every such run was 100% of a runner start, a checkout and a grep
for a result known in advance.

Before landing it I checked what a skipped check would cost: `branches/main/protection` → HTTP 404
(disabled), and the active ruleset `protect main` (id 16777099) carries only `deletion` and
`non_fast_forward` — **no required status checks**. A path-skipped run therefore cannot block a merge.

Verified on readback: both triggers now `['**/*.py']`, job body and both `PATTERNS` intact, LF
preserved, 2,210 B.

This is the same shape as `ce7af9d6` (protected-path-guard): the tool's own scope proves the input
cannot matter. Baseline for measuring the effect: **1,159 runs / 7d**; the check is whether the
PR-side count falls while `.py` PRs still get a run.

## Correction to my own previous note
I wrote that the commit step's worst case was "~14 min". At 15.7 min it was still running. Arithmetic:
the 480 s budget is checked *between* attempts, so the true ceiling is budget + one whole attempt
(fetch ≤120 s + pull ≤`GIT_PULL_TIMEOUT` + push ≤120 s). With those caps the ceiling is **≈16 min**,
and the step was sitting right at it. Still not a hang — but the bound I published was 2 min too tight.

## Still open
`48237612512` (regen) and `48236155786` (audit-fix) are both still `in_progress`; the hub is still
`76170434` (2026-12-08T13:44:55Z).
