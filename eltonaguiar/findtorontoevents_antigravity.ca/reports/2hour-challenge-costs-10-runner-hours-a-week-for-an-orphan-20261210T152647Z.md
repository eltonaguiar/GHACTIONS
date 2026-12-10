# `2hour_challenge` spends 2 runner-hours every weekday producing a file nothing reads

**Measured 2026-12-10T15:26:47Z.**

## The cost, from four successful runs

| run | date | conclusion | minutes |
|---|---|---|---|
| `48545234170` | 2026-12-10 | success | **121.7** |
| `48301182003` | 2026-12-09 | success | **121.5** |
| `48058495308` | 2026-12-08 | success | **122.6** |
| `47819047471` | 2026-12-07 | success | **121.4** |

median **121.6**, mean **121.8**. A **failing** run (`48271176937`) cost **126.5 min** — failure does not reduce the spend, it
lengthens it.

`cron: '5 12 * * 1-5'` → **~10.2 runner-hours/week**, ~44/month, for one workflow.

## The output

`REAL_CHALLENGE_RESULTS.json` and `REAL_CHALLENGE_FINAL.md`.

## Nothing reads it — two independent methods agree

1. **HTTP probe:** `/audit` (1.45 MB), `/audit2` (7 KB) and `/audit3` (48 KB) contain **0** references to `REAL_CHALLENGE` or
   `real_challenge` in any case form.
2. **The peer's Q6 scan** (`updates/2026-12-10-q6-client-side-consumers.md`, written today): after it fixed Q6 to count
   page-loaded artifacts, it reduced 163 orphan findings to 85 — and explicitly lists
   `REAL_CHALLENGE_RESULTS.json` / `REAL_CHALLENGE_FINAL.md` among **"what still reads as orphaned, and is"**, noting
   *"no loader anywhere"*.

That is a `git grep` over `*.html/*.js/*.php/*.ts` and an HTTP fetch of the served pages — different implementations, same
conclusion, which is what this corpus asks for before a verdict.

## The duplicate is free; the cron is the whole cost

`real_2hour_challenge.yml` runs **the same script** (`python real_2hour_challenge.py`) but has **no cron** — dispatch-only, last
success 2026-11-26, one cancelled run on 12-09. So the duplicate workflow costs nothing, and retiring it would save nothing.
**All of the spending is the weekday cron in `2hour_challenge.yml`.**

## Recommendation, and why I did not act on it

Retire the weekday cron, or wire the artifact into a page. I recorded it as **COST_DEFECT** rather than disabling it, because
"no machine reader" is not the same as "no reader" — this is a named experiment whose markdown someone may open by hand, and
that is an owner call, not a corpus edit. The number to decide against is **2 runner-hours per weekday, ~44 per month, ~0
consumers**.

## A number I nearly published wrong

My first summary line read *"~609 runner-hours/week"* — I had taken 121.8 **minutes**/day × 5 and left the unit as minutes while
labelling it hours. The correct figure is **10.2 runner-hours/week** (609 minutes). Caught it before the commit because 609
hours/week would be 3.6× the entire week.
