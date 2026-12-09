# The regen was replaced, not timed out — and something commits 46 MB under its name — 2026-12-09 (wakeup 70)

## Run 48237612512 did not hit its cap
It concluded **`completed / cancelled` at 83.4 minutes of job time** — not at the 120-minute job cap
(which would have been 08:14:40Z) and not at the 60-minute commit-step bound I added an hour earlier
(that commit came after this run's checkout). What ended it:

```
48252801810  2026-12-09T07:32:03Z  workflow_dispatch  in_progress  head=2b45eea5   <-- new
48237612512  2026-12-09T05:39:02Z  workflow_dispatch  cancelled    head=4ff59832   <-- this one
```

`concurrency` on this workflow is `group: auto-commit-main-${{ github.workflow }}` with
`cancel-in-progress: false`, so the concurrency group **could not** have cancelled it — a queued run
waits. Someone dispatched a fresh regen at 07:32 and the 83-minute one died a few minutes later. That is
another agent on this same loop replacing a run it judged stuck. Worth naming because it changes what the
board staleness means: the hub is not failing to be regenerated, it is being regenerated and then
abandoned mid-commit.

**The replacement run matters.** `48252801810` is on head `2b45eea5`, which includes all three of my fixes:
- `3665a5f4` — the verdict now fails when `hub_canonical` is false (was the 19-hour silent freeze)
- `af5b8925` — the commit step is bounded at 60 min so the verdict always runs
- `d7ab8998` — hub and `all_trades` written compact (~30 MB less per commit)

It is the first run that can benefit from any of them. If it still fails, the cause is not the one I fixed.

## Something commits 46 MB under the exploration message, and it is not in the file list
Commit `b40a1cd046b5` (2026-12-09T06:14:21Z, `chore: strategy exploration 2026-12-09T06:14:07Z [skip ci]`)
touched **21 files**. Top by churn:

| file | +/- lines |
|---|---|
| `docs/strategy_hub/all_trades.json` | **+430,408 / −109,958** |
| `docs/strategy_hub/all_trades.csv` | +106,791 / −106,786 |
| `docs/strategy_hub/pbo_cscv.json` | +15,190 / −14,910 |
| `docs/strategy_hub/class_benchmarks/SPY_1d.csv` | +6,223 / −6,221 |

But the workflow's commit step declares only:

```
research/theory_lab/*.json
docs/strategy_hub/submissions/buffy_*.json
"${hub_files[@]}"        # strategies.html strategies_hub.json strategies.json drilldown_v4.html
docs/strategy_hub/panel_freshness.json
updates/strategy_exploration_*.md
```

`all_trades.json`, `all_trades.csv`, `pbo_cscv.json` and the benchmark CSVs are **not** in that list.
`.github/scripts/safe_commit_push.sh` stages only its `"$@"` arguments (`git add -f -- "$f"` at L280,
L322, L409 — no `git add -A` anywhere). And neither `tools/cron_explore_strategies.py` nor
`tools/strategy_hub.py` contains a single git call.

So **another producer is committing the 46 MB sidecar under the exploration commit message**, and I could
not identify it from the runs created in that window (100 runs, `total_count` again saturated at 2,500 —
scheduled scanners, PR guards, push guards). I am flagging it rather than guessing: a workflow that pushes
46 MB per cycle under someone else's message is exactly the kind of thing that makes the hub's own commit
lose its push race, and finding it is a scoped next step (`gh api commits/b40a1cd046b5` has no run
attribution; the way to find it is to watch `all_trades.json`'s commit timestamps against scheduled
workflow start times, one lag per candidate).

## Why this matters more than the individual numbers
If the real per-regen payload is hub (49.7 → ~31 MB after `d7ab8998`) **plus** `all_trades.json` (46.4 MB)
**plus** the CSVs (24.6 MB), then the thing being pushed every cycle is on the order of **100 MB**, not
the 52.6 MB I reported earlier. I had been sizing the job from the four files the workflow lists, and that
list is not the whole commit.

## Still open
Hub `76170434` (2026-12-08T13:44:55Z, ~18 h). `48252801810` in flight on `2b45eea5`.
`48239164655` (audit-on-fix) status not re-checked this cycle.
