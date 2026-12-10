# Two copies of every workflow YAML, 298 of them disagree, and the published purpose data read the stale one

**Measured 2026-12-10T15:01:19Z.**

## The finding

Every workflow has **two** stored YAML copies:

| path | maintained by |
|---|---|
| `WORKFLOWS/<slug>/latest/workflow.yml` | `tools/refresh_workflow_yaml.py` (checks + rewrites) and `tools/check_trigger_consistency.py` |
| `WORKFLOWS/<slug>/workflow.yml` | **nothing** |

| | count |
|---|---|
| slugs with both copies | **443** |
| byte-identical | 145 |
| **differ** | **298 (67%)** |
| root-only | 0 |
| latest-only | 4 |

The freshness gate reported **"421 current / 0 stale"** through all of this, because it only knows about `latest/`.
**A gate cannot detect drift in a file it does not read**, and the corpus had two files claiming to be the same thing.

`meme-scanner-v2` is the clean proof: its root copy still advertises
`6-59/10 * * * *` + `26 */3 * * *` + `26 * * * *` — the retired **176 runs/day** — while `latest/` carries
`7 * * * *` + `28 */3 * * *` + `29 * * * *`, the current **48-56/day** that a peer committed today.

## The defect that mattered

`tools/build_purpose.py` read `WORKFLOWS/<slug>/workflow.yml` and its own docstring called that **"the source of truth"**.
So the published purpose/job data — the expandable rows on the corpus page — was generated from a copy that disagrees with
`main` for **298 of 443** workflows.

**Fixed:** the builder now reads `latest/workflow.yml`, falls back to the root copy only when no `latest/` exists (4 slugs), and
says which it used in `derived_from`. Regenerating `data/purpose.json` produced **2,190 insertions / 1,877 deletions**, and
`meme-scanner-v2` now publishes its current crons instead of the retired ones.

## Ratchet, not a permanently-red gate

`tools/check_workflow_yaml_duplicates.py` surveys the two copies and **fails only if the number of disagreeing copies grows
past the recorded ceiling (298)**. Failing on the existing 298 would be a red check nobody reads; the ratchet catches the thing
that actually matters — a new tool writing legacy root copies again. 5 negative-capable self-tests (identical, differing,
root-only, latest-only, missing dir) all pass, and `--check` exits 0 at the ceiling.

## Corrected census (my own number was wrong)

Re-measured from the **maintained** copies, the cron ask is:

| | this cycle, stale copies | corrected, maintained copies |
|---|---|---|
| scheduled workflows | 353 | **355** |
| asked runs/day | 3,604 | **4,017** |

The stale root copies **understated the load by 11%**. Top of the list now: `crypto-winner-scan` 100/day,
`ml-battleground-c` 96, `realtime-challenge` 96, `sports-data-snapshots` 96, `meme-scanner-v2` 56.
Tier split: 1 workflow ≥100, 27 at 40-99 (1,449/day), 64 at 20-39 (1,554/day), 202 below 20 (888/day).

## The `meme-scanner-v2` question answered with a log line

Its scheduled failures are **real**, not zero-job artifacts: 29 of 100 recent runs failed, **27 of those on `schedule` with a
job** (only 2 zero-job pushes). The cited line from run `48471097161`:

```
Win Rate: 4.6%
Avg P&L: -0.434372549019608%
Unique Pairs: 33
Total Scans: 130
Data Freshness: CRITICAL
##[error] data_freshness is not fresh - the scanner is not updating
```

So the workflow **fails by diagnosing itself**: the scan runs, reports a **4.6% win rate** and **−0.434% average P&L** over 130
scans, then exits 1 because its data is not fresh. It is not a frequency problem — the 144/day sub-hourly cron bought no
freshness — which is exactly the reasoning the peer's commit comment records. Measured cost of the whole workflow:
**73 runner-minutes across 100 runs** (median 44 s) ≈ 1.4 runner-hours/day.

## Rule

**If two files claim to be the same artifact, the gate must know about both or say which one it certifies.** The corpus ran a
`current 421 / 0 stale` gate for weeks while the copy it fed its own page from was a third of the repo out of date.
