# PROVISIONAL_GREEN reaches zero — and the last one was committing a 692 KB orphan file

**When:** 2026-12-10 11:56–12:05Z · **Verdicts touched:** 1 promoted, 2 run ids corrected · **FTE PR:** #2003

## `prediction-quality-tracker`: promoted on a real side effect

Run **48537865790** (11:41Z, all 11 steps success):

```
python alpha_engine/prediction_quality_tracker.py
[main 00dfd3f9] Auto-update prediction quality metrics 2026-12-10 11:42 UTC [skip ci]
1 file changed, 32 insertions(+), 32 deletions(-)
```

That is a genuine write-and-commit, so `GREEN_VERIFIED` is the right verdict. Two measurements matter more than the verdict:

| | |
|---|---|
| committed file | `alpha_engine/data/prediction_quality_history.json` — **707,980 bytes** |
| commits on 2026-12-10 | **16** (the pattern started today) |
| `.gitignore` | **lists it** |
| how it gets in anyway | `git add -f` — force-add |
| readers | **0** (workflow, script, `.gitignore`, six prose docs; no `audit_trail/`, `audit_dashboard/`, `alpha_engine/` consumer) |

A file `.gitignore` was told to keep out — by the 2026-05-25 git-bloat lockdown — was being force-added every hour, 692 KB a copy,
for data nothing reads. Sixteen commits in twelve hours is ~11 MB of uncompressed objects (delta-compressed in reality; the
pattern is the finding).

**Fixed in #2003** (`cb05d64c`): `37 * * * *` → `37 */6 * * *`, **24 → 4 commits/day**, series shape and git history preserved,
reversible in one line. The commit step was deliberately **not** removed — whether this series needs to survive 90 days in git is
a product decision. If nothing ever reads it, `actions/upload-artifact` is the cheaper endgame.

This is the direct answer to "what are the most frequent jobs, can their frequency be reduced?": yes — and the check that made it
possible was *who reads the output*, not how often it runs.

## PROVISIONAL_GREEN is now 0

The corpus has no row left whose only evidence is a green badge. Every remaining row is either green **with** a log-backed
review, or carries a defect verdict:

| verdict | row |
|---|---|
| RED | `rapid-validation-CLAUDECODE_Feb152026` (server returns HTTP 500) |
| RED | `torontoevent-rapid-validation` (same 500, verified twice) |
| SILENT_FAILURE | `alpha-engine-live` (MySQL grant) |
| SILENT_FAILURE | `worldclass-pipeline` (MySQL grant + FRED 400s) |
| COST_DEFECT | `audit-dashboard` (63–125 min job on a 3-hourly cron) |
| NEVER_RAN | `_schedule-fields` |

## Housekeeping the same hour

Two rows' `last_completed_run` contradicted the runs their own notes cite, so both were corrected to the exact run they verified:
`torontoevent-rapid-validation` → **48539825018** (11:52:48Z) and `rapid-validation-CLAUDECODE_Feb152026` → **48534610219**
(11:21:48Z). A row that cites a run it does not list is the defect this corpus exists to catch.

Stored YAML snapshots re-checked after the merge: **440 current / 0 stale / 20 with no file on main**.
