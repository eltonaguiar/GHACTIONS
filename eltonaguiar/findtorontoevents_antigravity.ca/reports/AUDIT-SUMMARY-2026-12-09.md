# GHA audit — consolidated record, 2026-12-09

Everything below was measured, not inferred. Where a claim of mine was wrong, the correction is listed
next to it. Individual evidence lives in `reports/`; this is the index.

## 1. The corpus's own numbers are wrong in a specific direction
| corpus says | measured | why |
|---|---|---|
| 442 files / **421 active** / 15 disabled | **385 active / 49 `disabled_manually`** (434 total) | the corpus counts filename suffixes (`.disabled`/`.retired`); GitHub's `disabled_manually` is a *state on a normal .yml*. It overstates active work by 36 and understates disabled by 34. |
| "Workflow YAML stored 442/442" | complete but **8% stale**: 35 corpus entries no longer exist on main, 2 files on main are absent from the corpus | 100% of one commit (`92f20c3`) is not "current". Two proposed fixes of mine were phantoms because of this. |
| "8 RED workflows" | 14 distinct workflows failed in a 4.5h window | branch-scoped and merge-tree failures inflate the count. |
| "ci-tests is ~55% of waste" | **~75%** of measured runner burn | median 9.1 min x ~400 triggers/day = **~3,780 min/day**; the next eight workflows total ~1,260. |

## 2. Answers to the four questions asked
**Non-scheduled active workflows (28 measured).** Two have **never run** (`_dynamic-runner-template.yml`,
`gha-scan-job.yml`). Seven `ops-ftp-*` / `ops-htaccess-audit` probes ran **1-2 times, all on 2026-11-26**
(a single debugging session) - harmless to keep, not part of the estate. The rest are regular: e.g.
`deploy-fte-events-json` 256 runs, `f821-gate` 269, `masking-policy-lint` 925, `ci` 1,528.
Only **3 of 28** push-triggered workflows lack `paths` filters.

**Financial workflows.** The `/audit` chain is real and current: 26 of 51 `active_picks*`/`picks_now*`
files are live (many within minutes), 25 are stale - the oldest frozen **199 days** on 2026-05-23
(`genome/data/{contrarian,hyperparam,momentum,multitf,neat}_active_picks.json`,
`ml_battleground/ensemble_data/`). So "N models feed the board" is ~2x wrong if it counts files.
**Value = a live monitoring surface, not a proven edge:** the repo's own audit has 0/23 hypotheses
surviving out-of-sample/effective-N/capital gates, all 9 classes `sizing_allowed: false`.

**Most frequent jobs.** `deploy-competition-to-site` **27,696** runs - not `deploy-findcryptopairs-ftp`
(8,295), which is what I first reported from a 14-workflow sample. The heaviest-frequency workflows are
**not** the expensive ones: `no-stale-db-passwords` runs 484x/day for 282 min; `ci-tests` runs ~400x/day
for 3,780 min. **The frequency lever is wrong; the duration x scope lever is right.**

**Can frequency be reduced?** For the top job, no - it is event-chained (`workflow_run` on NOW Scanner
at 2/hour), so cutting a cron changes nothing. What would work is splitting the 9,655-test suite.

## 3. Fixes landed, and how each was verified
| commit | what | evidence |
|---|---|---|
| `87669c43` | pythonpath guard test synthesised an offender instead of copying a fixed file | failure gone in run 48223273818 |
| `2c17fcad` | panel-freshness test selects the verdict step by behaviour, not by its name | both selectors executed against live YAML; old one reproduces `assert []` |
| `1e332cdd` | `prereg-denominator-guard` pins raised to the v7 floor | ci-tests 8 failed -> 6 |
| `a9cb30bd`,`ac10fde1` | FTP publishers: `cancel-in-progress: false` + `queue: max` | run 48226239685 success, both FTP steps green |
| `1ddfb437` | **revert** of my `*.json` removal in conflict-marker-check | verified read-back; the guard's own header shows JSON is its founding case |
| `14a6246f` | hub regen verdict is default-deny (a skipped check can no longer pass) | defect reproduced in bash: old init -> exit 0, new -> exit 1 |
| `bd1bce6c` | duplicate-mapping-key test for `actionlint.yaml` | PASSED in ci-tests; fires on a synthetic merge-tree duplicate |
| `317b16d2` | PR #1739: move the `queue` exemptions to main's offset | pull_request lint red -> **green** |
| `e8419d1b` | `/audit` payload tolerates a list-shaped goldmine file | pending (run 48236155786) |
| `7e68f604` | goldmine collector records the payload shape each run | step green; **printed line unverified** (job log 0 bytes) |
| `update-branch` x6 | PRs #1648/1664/1727/1731/1732/1736 rebased onto main | all seven PRs now green on both actionlint checks |

## 4. Corrections I had to issue against myself
1. `movies-database-refresh` has 0 runs - **it is not a file**, it is a concurrency group; my zero came from `json.loads(404).get("total_count") or 0`.
2. `/audit/` and `dashboard_data.json` "return 0 bytes" - my curl was UA-filtered; both are healthy (1.46 MB / 29.6 MB).
3. "strategy-exploration takes ~24 min" - one run; **median is 41.4 min** over 14 runs.
4. "7 PRs share the merge-tree duplicate cause" - **two causes**; only #1739 was the duplicate.
5. "workflow-lint is dead for 37 runs" - **it is alive**; main's push lint is green. Only PR merge trees fail.
6. "deploy-findcryptopairs-ftp is the most-run workflow" - a 14-workflow sample, not the population.
7. "adopt 9.4 / switch the pipeline to total return" - **withdrawn**; 3 of 4 anchors are price-only and PC-09 is the lone total-return outlier.
8. Elapsed-time claims made from a timestamp (twice) and a run called "wedged" at 7 minutes - it was fine.

## 5. Open, with owners
- **PC-09 / anchor basis** - a decision, not a chore. Canon is 3-of-4 price-only; PC-09's 10.7 is total-return. Note the direction: adopting price-only lowers the hurdle (PC-09 excess 0.5 -> 1.8 pp), and on a total-return basis **BOND_TLT_TREND's published BEATS (+2.0) flips to LAGS (-1.4)**.
- **Six ci-tests failures** - three are an exit-code contract disagreement (`hpf.main()` returns 2 where the test asserts 1); three are an absent `trade_definition`/`net_pct` plus a runner that does not refuse a unit-less registry. The last is a **gate being absent**, not a test being wrong.
- **`actionlint.yaml` needs one owner** - two PRs adding the same exemption collide on merge, and no branch-local test can see it.
- **A `[skip ci]` data job can change a file's SHAPE** - that is how /audit went down for four hours.
