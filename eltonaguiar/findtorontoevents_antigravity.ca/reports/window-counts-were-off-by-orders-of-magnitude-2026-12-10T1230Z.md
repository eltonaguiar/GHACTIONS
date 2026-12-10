# The shallow-clone error was not cosmetic: window counts were off by orders of magnitude

**When:** 2026-12-10 ~12:30Z · **Corrects:** the "data-commit volume" report and the `prediction-quality-tracker` rationale

## What I did to measure it properly

The local clone is shallow (937 of 382,329 commits), so `git log` counts were window counts. The commits API gives the real
number, but its `Link` header emits **only `rel="next"`** — there is no `rel="last"`, so a one-request "commit count" is not
available. Paginating `per_page=100` until a short page is:

| file | lifetime commits |
|---|---|
| `alpha_engine/data/prediction_quality_history.json` | **> 800** (8-page cap reached) |
| `data/freshpicks_gate_state.json` | **> 800** (8-page cap reached) |
| `copy_trader_intel/data/polymarket_trader_profiles.json` | **> 800** (8-page cap reached) |

Each of those exceeded the 800-commit measurement cap, so the true figures are larger still. Every one is an *hourly or
sub-hourly committer* with a long history.

## What I published, and what is true

| published claim | truth |
|---|---|
| `data/freshpicks_gate_state.json` — "**1 commit total**" | **> 800 lifetime commits**. The window happened to contain one. |
| `prediction_quality_history.json` — "16 commits, **first commit 2026-12-10**, pattern started today" | **> 800 lifetime commits**; the "started today" reading was the shallow boundary, not the file's beginning. |
| `polymarket_trader_profiles.json` — "9 commits today" | still true (today is inside the window), but its lifetime count is **> 800**, not 9. |

So the conclusion I drew — "the pattern started today" — was an artefact of where the clone's history begins. A file with >800
commits was described as having 1.

## Why #2003 still stands, and is in fact better supported

The `prediction-quality-tracker` cadence change (24 → 4 commits/day) was justified by 692 KB × 16 commits/day. With >800
lifetime commits at hourly cadence, the file is a **long-standing hourly committer**, so the 4× reduction is a permanent
saving rather than a fix to a one-day pattern. The narrower correction from earlier still applies: the file is state
persistence (the script loads it back), so the argument is about commit volume at a fixed 692 KB size, not about a dead file.

## The method rule, tightened

Last cycle's rule was "print `--is-shallow-repository` before any git-log figure". That was not enough — I printed it, then
quoted the window counts anyway in the same report. The stricter rule:

1. If the clone is shallow, **do not quote a `git log` count at all**. Either paginate the commits API, or write
   "≥ N within the visible window".
2. When using the commits API, remember there is **no `rel="last"`** on `/commits?path=`; paginate or state the cap.
3. Any sentence of the form "this pattern started / this file is new" needs a *first-commit* lookup that is not
   boundary-limited. In a shallow clone that lookup is unavailable, and the honest answer is "unknown".

The corpus already treats an expired log as *unverified* rather than passing. A commit count from a shallow clone deserves the
same treatment, and for the same reason: the absence of evidence was being read as evidence of absence.
