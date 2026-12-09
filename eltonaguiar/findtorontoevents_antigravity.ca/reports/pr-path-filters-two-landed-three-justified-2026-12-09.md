# PR path filters: two guards narrowed, three justified — 2026-12-09 (wakeup 103)

Which of the 26 auto-triggered, regularly-called non-schedule workflows fire on **every** pull request
regardless of the diff? Parsed every `on:` block, distinguishing an absent key from one present with a null value
(a bare `pull_request:` means all branches, no path filter). Six fired unfiltered for **6,245 min**.

## Landed — `15a1c61e2d88`
Mirrored each workflow's **own** push `paths:` into its bare `pull_request:`:

| workflow | runs | min | why the filter cannot change a verdict |
|---|---|---|---|
| `conflict-marker-check` | 733 | 753 | greps exactly the extensions its push filter already names; its own header records **99 of the last 100 runs were pull_request** and 1 push — the volume is the unfiltered side |
| `schedule-guard-gate` | 248 | 528 | lints schedule guards over workflow files plus 3 named scripts/tests — nothing else can alter the verdict |

Safety checks before landing: no test in `tests/`, `tools/tests/` or `scripts/` pins either workflow's triggers (the
single reference in `scripts/gha_workflow_audit.py` is a comment); the active `protect main` ruleset requires no
status checks, so a skipped run cannot block a merge; both files still parse and PR paths equal push paths exactly.

## Still unfiltered — 5,155 min, and only one is a defect
| workflow | runs | min | verdict |
|---|---|---|---|
| `ci` | 895 | 2,029 | push on its branches with **no** path filter; validates all tracked `.py`, all workflow `.yml`, JS syntax and `audit_dashboard/data/*.json`. Narrowing needs a per-run breakdown — **blocked on quota** |
| `protected-path-guard` | 779 | 1,102 | **leave alone** — deliberately unfiltered: stale trees delete protected files through the merge diff (2026-12-05) |
| `tribunal-runtime-gate` | 706 | 743 | **does not read the PR diff at all.** It downloads the live payload from findtorontoevents.ca and asserts tribunal sleeves exist. A gate whose verdict no PR can influence cannot inform a merge. **Proposed** for schedule/push-only; not landed, because removing a gate is a policy decision |

## Two traps that nearly produced a wrong answer
1. **The corpus YAML is a snapshot.** Classifying from `WORKFLOWS/*/latest/workflow.yml` said
   `no-stale-db-passwords` still had an unfiltered PR side — but commit `0b768be25dfe` had already fixed it and the
   snapshot predates the fix. *Classify against main, not the corpus.*
2. **`raw.githubusercontent.com` lags a fresh commit.** After the push it served the old 1,772 B file for minutes,
   including with a cache-busting query param. `git show origin/main:<path>` had the new content and
   `git merge-base --is-ancestor 15a1c61e origin/main` returned 0. *Verify a landing with git, never with the CDN.*

## Quota, and what it forced
Core API hit **0/5000 at 10:18Z** (second exhaustion this loop). Everything above except the edit itself was done
with **zero REST calls**: a sparse git clone (`blob:none`, depth 1) plus plain HTTPS reads. The clone now edits and
pushes workflows, and the ~11-minute push cadence means a landing is `fetch → rebase → push` in a tight loop until
accepted — my first two attempts lost the race. `#1551` and the `copy-trader` validation are queued until quota
returns.
