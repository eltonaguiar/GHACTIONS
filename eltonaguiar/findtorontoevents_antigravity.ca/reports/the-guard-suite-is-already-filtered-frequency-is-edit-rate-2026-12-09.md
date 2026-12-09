# The guard suite is already filtered — frequency is edit rate, not triggers — 2026-12-09 (wakeup 74)

Two results this cycle: one correction to my own timing arithmetic, and a negative result that closes the
"can the most frequent jobs be reduced" question.

## Correction: checkout is not a fixed 25 minutes
| run | `Run actions/checkout@v7` |
|---|---|
| `48237612512` (05:39Z) | **25.7 min** |
| `48252801810` (07:36Z) | **0.4 min** |

Same workflow, same `fetch-depth: 1`. My "~50 min of pre-commit work (checkout 25.7 + explore 24.2)" from
wakeup 68 was built on an outlier. The pre-commit cost ranges **~25 min to ~50 min**, so any job-cap
arithmetic has to use the range, not the worst case presented as typical. The 60-minute commit-step bound
(`af5b8925`) is still correct as a floor for the verdict, but the job was never as close to its 120-minute
cap as I said.

## The guard suite is already path-filtered — checked individually this cycle
| workflow | runs/7d | triggers | verdict |
|---|---|---|---|
| Workflow lint (actionlint) | 1,062 | push **and** PR: `.github/workflows/**`, `.github/actionlint.yaml`, `tests/test_workflow_lint_gate.py`, `tools/gha_*.py`, `tests/test_action_pin_baseline.py` | **correctly scoped** |
| panel-filename-guard | 602 | push **and** PR: `tools/**`, `alpha_engine/**`, `audit_trail/**`, `audit_dashboard/**` | **correctly scoped** |
| ci-tests | 941 | push **and** PR paths | correctly scoped |
| Protected Path Guard | 1,000 | push paths; PR unfiltered **by design** (stale-tree deletions show in the merge diff) | correct, comment fixed at `1a4d5087` |
| Secret Scan (M-043) | 744 | PR, no paths — on purpose: a secret can be committed in *any* file, a path filter would create a blind spot | correct |
| Conflict Marker Check | 796 | push paths; PR unfiltered | defensible but inconsistent — markers can also appear in a `.txt`/`.ts` file the push list omits, so the list is already an imperfect tradeoff |
| **CI** | 928 | **every push to main, no paths** | **stated policy** — header: "CI — install dependencies, lint, build on **every** push to main… 'CI green' therefore means 'these gates ran'" |
| No stale DB passwords | 1,159 | PR was unfiltered → **fixed** at `0b768be2` (job greps only `--include="*.py"`) | fixed this session |

## What that means for the question
**There is no further frequency reduction available by narrowing triggers.** Of the 17 guard-class workflows
I measured at 10,645 runs/week, the hot ones are either already path-filtered, unfiltered for a reason that
holds (secret scan, protected path), or unfiltered as a documented policy (`ci.yml`). The one that was
provably over-triggered — `no-stale-db-passwords` at 1,159/week — is the one I fixed.

The volume is therefore **edit-rate-driven, not trigger-driven**. `main` takes a commit every 10 s (median,
measured), and each non-`[skip ci]` push fires this suite. The remaining levers are not workflow edits:
1. **Fewer edits** — today's burst is largely agents (me included) committing workflow and tooling changes;
   each one re-lints 400+ workflows.
2. **Consolidate the 17 guards into one matrix job** — that cuts runner startups and check-run noise, not
   the number of checks. A structural change, not a filter.
3. **`ci.yml` narrowing** — I deliberately did not do it: its header states that every push to main gets a
   verdict, and nothing is required by the ruleset, so there is no harm to fix, only policy to overturn.

## Live state
Regen `48252801810`: `in_progress`, currently in `Run exploration`, job
12 min.
Hub still `76170434` (2026-12-08T13:44:55Z).
