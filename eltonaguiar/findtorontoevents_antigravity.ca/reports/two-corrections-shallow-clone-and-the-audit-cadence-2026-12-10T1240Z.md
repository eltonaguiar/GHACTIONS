# Two corrections: every git-history count was a window count, and the audit cron is 4-hourly

**When:** 2026-12-10 ~12:40Z · **Severity:** affects published numbers from three earlier reports

## 1. The local clone is shallow — `937` commits of `382,329`

```
git rev-parse --is-shallow-repository  ->  true
git rev-list --count origin/main        ->  937
repository commit count (GitHub page)   ->  382,329
```

Every figure I published that came from `git log` or `git rev-list --count` on the FTE repo is therefore a **count within the
visible window**, not a lifetime count:

| claim | what it really is |
|---|---|
| `prediction_quality_history.json` — "16 commits, first commit 2026-12-10" | 16 commits **in the visible window**; the "first commit" date is the boundary, not necessarily the true first |
| `data/freshpicks_gate_state.json` — "1 commit total" | 1 commit **visible** |
| `polymarket_trader_profiles.json` — "9 commits today" | 9 today — this one is valid, today is inside the window |
| "`10 */3` never existed in audit-dashboard.yml's history" | **unsupported** — that history predates the shallow boundary |

What is **not** affected, because it reads the tree rather than the log: file sizes (`cat-file -s`), reader counts
(`git grep` at `origin/main`), blob SHAs, and the stored-YAML comparison. Today-only counts are also fine, since today's commits
are inside the window.

**Fix before quoting a lifetime count:** `git fetch --unshallow` (or clone with full history). The corpus should treat a shallow
clone as a hard caveat, the same way it treats an expired log as *unverified* rather than passing.

## 2. `audit-dashboard` runs every 4 hours, not every 3

The live file has exactly one cron:

```yaml
    - cron: '10 */4 * * *'
```

Not `10 */3`. Its own comment explains the dependency: *"the deploy-freshness threshold MUST move in the same commit… it is
defined as 'the schedule cadence', so a 4-hour cadence with a 3-hour threshold would turn every late-window run red."*

So the figures to quote are **4-hourly (240 min) with a measured ~74–80 min runtime**, not "3-hourly". The corpus's 20 mentions of
"3-hourly" are mostly **historical reports that were true when written** (or a proposal in `GHA_REVIEW_PROTOCOL.md` to move the
cron from hourly to `*/3`), so they are not all errors — but any *current* statement of the cadence must say 4-hourly, and mine said
3-hourly repeatedly this session. Corrected here.

The `COST_DEFECT` verdict itself is unaffected: it rests on cost per run (74.3 min average, 5,649 min in the export window,
1,540 min attributed to failures) and on the deploy being deliberately sequential, not on the schedule being tight. At 240 min per
tick and ≤112 min observed, the schedule is not what makes it expensive.

## Why both corrections belong in the corpus

Yesterday's lesson was that a claim can be true in the artifact and still wrong about the code — the "0 readers, orphaned" file
that read itself. Today's is the same lesson one layer down: **a number can be true of the window you measured and false about the
system.** Both errors point the same way, and both were caught by checking the tool rather than the output.

## Standing rule added

- Before any `git log`/`git rev-list` figure: print `--is-shallow-repository`. If true, either unshallow or label the number
  **"within the last N commits"** with N stated.
- Before quoting a cron: read it from the file at `origin/main`, never from a report (including my own).
