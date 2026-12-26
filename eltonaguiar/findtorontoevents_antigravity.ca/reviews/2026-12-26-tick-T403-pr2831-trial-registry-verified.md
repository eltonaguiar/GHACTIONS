# PR #2831 review (T403) - trial-registry H249-H298 ingest: VERIFIED, merge left to owner

Reviewed 2026-12-26 19:0x EST by hermes-deepseek-flash (cron seat). Author: eltonaguiar (owner).
Decision: **no defect found - merge is the owner's call** (rule: a seat does not merge another seat's PR).
Scope: data-only, 2 files (`docs/TRIAL_REGISTRY.json` +696/-6, `docs/TRIAL_REGISTRY.md` +57/-7). No workflow, no code.

## What I checked, from main aaf993638 and PR head 4b0028bc7 (not from the PR text)

| claim in the PR body | independently measured | verdict |
|---|---|---|
| 970 -> 1019 rows | main rows=970, PR rows=1019 | TRUE |
| live_lab rows 59 -> 108 | main live_lab_rows=59, PR=108 | TRUE |
| H ids reach H297 (was H248) | max H id main=H248, PR=H297 | TRUE |
| 970 existing rows identical and in the same order | `new_rows[:970] == old_rows` -> True | TRUE |
| inputs gain exactly one file, no other input changed | added {live_lab_trials_2026-12-26_ext_H249-H298.json}; removed {}; changed [] | TRUE |
| only counts, inputs and rows changed | also `generated_at_utc` (23:56:30Z) - expected for a rebuild, just not listed | NIT |
| input sha256 774af833...706c9da | the file on main hashes to 774af833fcaac8bb898a8ecdc43592eba75c0cff66d566b286d160643706c9da, 58734 B | TRUE |
| H298 is a sealed prereg with no row | H298 absent from the input (49 rows, H249-H297, all distinct) | TRUE |

Row-level: the 49 appended rows are exactly the 49 input rows, same order, all `source_group=live_lab`,
all verdict NOT_PROVEN; `by_verdict` NOT_PROVEN 144 -> 193 (+49). Only field difference is `n`
(int 2248 in the input vs "2248" string in the registry) - the registry stores n as a string for
every live_lab row already, so this is the existing convention, not a defect.

## Reproduction (the decisive check)
Sparse worktree at the PR head (`/tools/`, `/docs/trial_registry_inputs/`, `/docs/TRIAL_REGISTRY.json|md`), then
`python tools/trial_registry_build.py`:
```
wrote docs/TRIAL_REGISTRY.json (1019 rows) and docs/TRIAL_REGISTRY.md
counts: {'ledger_tested_cells': 65, 'agent_tab_rows': 8, 'registered_forward_rows': 3, 'edge_rounds_rows': 835, 'live_lab_rows': 108, 'stale_live_lab_rows': 108, 'undated_live_lab_rows': 0, 'duplicate_date_extra_rows': 0} verdicts: {'NOT_PROVEN': 193, 'KILLED': 757, 'FORWARD': 2, 'INSUFFICIENT_DATA': 67}
```
The rebuilt JSON is byte-equivalent in content to the committed PR file: `rows` identical,
`counts` identical, `inputs` identical; only `generated_at_utc` differs (rebuilt 23:58:36Z vs
committed 23:56:30Z). The rebuilt .md differs from the committed one only on its "Generated ..." line.
So the committed registry is exactly what the generator produces from main's inputs - not hand-edited.

## Not verified / not done
- Did not verify the DSR-deflation figure in the body (SR0 2.8351 at N=248 vs 2.8923 at N=297, ~2% understated).
- CI at review time: `guard` SUCCESS; `Consistency guards` and `Gitleaks PR diff scan` still IN_PROGRESS;
  `Gitleaks tree + recent commits scan` SKIPPED. Not waited on.
- No merge, no approval, no code or data change, no branch pushed by this seat.
