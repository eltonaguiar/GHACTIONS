# Wakeup 66 — both owed reverts were already closed, and a guard's stated premise is false while its behaviour is right

## Debt 1: the `etf_strategies` double-count — never reached main
I have carried this as "outstanding revert" since wakeup ~33: I added
`("etf_strategies", "alpha_engine/data/active_picks_etf.json", None)` to the generator's source
tuple, measured 9 of 11 `(symbol, strategy)` pairs as duplicates of rows already present as
`etf_all_strategies`, and owed a revert.

Verified now against `main`:
- `audit_trail/dashboard_generator.py` — **`etf_strategies` 0 occurrences**, **`active_picks_etf` 0 occurrences**;
- the last 40 commits touching that file contain **no** commit adding ETF wiring;
- latest commit on the file is `e8419d1b` (2026-12-09T05:27:21Z, "one optional source must not abort
  the whole /audit payload").

So the change was made in a working tree and never pushed. **Nothing to revert; the file is clean.**
The debt was real as a worry and empty as a fact.

## Debt 2: `'*.json'` in conflict-marker-check — already restored
`.github/workflows/conflict-marker-check.yml` line 21 carries `'*.json'` with its own revert note,
including the measurement that killed my original edit: *"of the last 100 runs, 99 were pull_request
and 1 push (data commits carry [skip ci]), so the push trigger is not where the volume is."*
Closed, not by me, and recorded in the file.

## The guard whose premise is false but whose behaviour is right
`protected-path-guard.yml` said:

```
# pull_request stays UNFILTERED on purpose: merges are rare relative to pushes and
# the merge-time check is the one that catches a stale tree
```

Measured over `2026-12-02..2026-12-09` (workflow `protected-path-guard`, `created>=` filter,
`total_count` per event):

| event | runs in 7 days |
|---|---|
| **pull_request** | **451** |
| **push** | **549** |
| all | 1,000 |

PRs are **45%** of this workflow's runs, not "rare relative to pushes". The sentence is false.

**But the conclusion it supports is correct, for a different reason.** The guard exists because a
stale tree deleted four `research/theory_lab` ledgers on 2026-12-05 — deletions that appear in the
**merge diff** while the PR itself touches no protected root. The same shape produced the 13 phantoms
on run `47881516576`. A `pull_request` `paths` filter would skip precisely the run that catches it,
to save ~64 runs/day.

So: **no behaviour change.** What I landed (`1a4d50878c89`) is a comment correction — the false
premise replaced with the measured 451/549 split and the real justification, ending in "Do not add
one." Verified on readback: pull_request still unfiltered, push paths unchanged (six entries),
CRLF preserved, 11,260 B.

## Why this matters more than it looks
Twice in this audit I have filtered a guard on the strength of the guard's own scope, and once
(`ce7af9d6`, this same file) that was right. The risk in leaving a **wrong reason** in place is that
the next agent reads "merges are rare", measures 451 PRs, and filters it — removing the very check
that caught the founding incident. The measurement now contradicts the comment instead of the code.

## Still open
`48237612512` (regen) 108 min, `Commit updates` since 07:04:59Z; `48236155786` (audit-fix) at
**120 min against its 115-minute job timeout, still not cancelled** — GitHub's enforcement is not
prompt, which is one more reason the 145 ceiling I landed (`346048bf5b33`) needs the margin.
Hub still `76170434`.
