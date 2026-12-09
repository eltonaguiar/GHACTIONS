# The non-scheduled workflows are 55 % of all runner minutes — and ci-tests cannot complete on main
2026-12-09 (wakeup 102). Derived from `data/workflows.json` (444 rows), then verified against live runs. Machine copy:
`_state/non-schedule-census-2026-12-09.json`.

## The 71 active non-scheduled workflows, classified
| class | count | minutes |
|---|---|---|
| **auto-triggered, regularly called (≥10 runs)** | **26** | **26,225** |
| auto-triggered, occasional (1–9) | 8 | 26 |
| auto-triggered, never in window | 3 | 0 |
| manual only, regularly called | 1 | 67 |
| manual only, occasional | 6 | 34 |
| **manual only, never run** | **27** | **0** |

**The answer to "is there any harm in keeping them enabled":** for 27 dispatch-only workflows that have never fired
(`ops-ftp-*` ×5, `deploy-movieshows*`, `deploy-fc-api-*`, `fix-ghost-cards`, `db-credentials-test`, …) the harm is
**none** — 0 minutes, 0 noise, they wait for a human. For the 26 auto-triggered ones the harm is **437 hours** of
runner time in the window, and they are not a tail: they are **55 %** of the estate's ~47,975 minutes. The
"scheduled workflows are the estate" framing is wrong.

## Where the 26 put their minutes
| workflow | triggers | runs | min | fail% | avg |
|---|---|---|---|---|---|
| **ci-tests** | pr, push, dispatch | 849 | **14,106** | **60.7** | **16.6** |
| ci | push, dispatch | 895 | 2,029 | 0.6 | 2.3 |
| deploy-competition-to-site | push, dispatch, run | 1,013 | 1,454 | 0.0 | 1.4 |
| protected-path-guard | pr, push, dispatch | 779 | 1,102 | 4.3 | 1.4 |
| no-stale-db-passwords | pr, push | 1,072 | 1,090 | 0.0 | 1.0 |
| workflow-lint | pr, push, dispatch | 808 | 818 | **15.3** | 1.0 |
| conflict-marker-check | pr, push, dispatch | 733 | 753 | 0.0 | 1.0 |
| tribunal-runtime-gate | pr, dispatch | 706 | 743 | 0.0 | 1.1 |
| panel-filename-guard | pr, push, dispatch | 512 | 673 | 4.5 | 1.3 |
| verification-tests | pr, push, dispatch | 371 | 647 | 0.5 | 1.7 |
| db-password-leak-guard | pull_request | 590 | 598 | 0.0 | 1.0 |
| schedule-guard-gate | pr, push, dispatch | 248 | 528 | 0.0 | 2.1 |
| torontoevent-deploy-competition | push, dispatch, run | 191 | 408 | 0.0 | 2.1 |
| validation-gates | pr, push, dispatch | 81 | 371 | 0.0 | 4.6 |
| masking-policy-lint | pull_request | 341 | 349 | 0.0 | 1.0 |
| f821-gate · walkforward-gate · hypothesis-registry-guard · ueps_smoke_tests · money-ready-registry-gate · quant-auditor-fast-pr · deploy-fte-index · deploy-fte-events-json · php52-compat-lint · bestiejob-page-qa · php52-gate | | 12–173 | 12–173 | 0.0 | 1.0–3.3 |

Eleven guard-class workflows (`protected-path-guard`, `no-stale-db-passwords`, `workflow-lint`,
`conflict-marker-check`, `tribunal-runtime-gate`, `panel-filename-guard`, `db-password-leak-guard`,
`schedule-guard-gate`, `masking-policy-lint`, `f821-gate`, `php52-gate`) spend **~7,200 minutes** at 1.0–2.1 min per
run. They are individually cheap; the bill is **frequency**, not duration.

## ci-tests: the gate cannot complete, and it is arithmetic, not a bug
Live sample: **60 runs, 2026-12-09 03:58 → 10:13Z (6.25 h)**.

```
push           cancelled 17   failure  9   success  6
pull_request   failure   12   success  6   cancelled 2
workflow_disp  success    2   failure  2
schedule       success    1   failure  1
```

- **Main-only, no branch confusion:** `ci-tests.yml` already has `push: branches: [main]` plus path filters, so these
  are main-branch runs. **28 of the 43 non-success runs are on `main`.**
- **Non-success rate 74.1 %** (43/58 completed) — worse than the export's 60.7 %.
- **Cadence:** 33 push runs in 6.25 h = **one push every 11.3 min**. The suite averages **16.6 min**.

**With a 17-minute suite on an 11-minute push cadence and `cancel-in-progress`, more than half of every run set is
killed before it can report — 17 of 31 push runs were cancelled.** No amount of fixing test flakes changes that; the
gate is structurally unable to be green on main. Three honest options, in order of cost:

1. **Split the suite** so a shard finishes inside the push cadence (the only option that keeps main gated).
2. **Stop gating main**: run ci-tests on `pull_request` + one scheduled main run per night, and accept that main's
   badge is post-hoc. Cheapest, and honest.
3. `cancel-in-progress: false` — **not** recommended alone: at 5.3 pushes/hour against a 17-min suite the queue grows
   monotonically and simply moves the failure from "cancelled" to "stale".

## Caveat found in the corpus data model
`cost.runs` counts **export rows, which are job-based**. A workflow that fires but produces no jobs therefore reads as
0 runs: `prereg-denominator-guard` and `workflow-pythonpath-guard` both show 0 runs while both appear in the 355
phantom runs of 08:57–09:01Z (jobs = 0). **Do not read `runs: 0` as "never fires".**
