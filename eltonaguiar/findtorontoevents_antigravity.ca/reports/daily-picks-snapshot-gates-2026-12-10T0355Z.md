# `Daily Picks Snapshot` — 25/100, the repo's worst workflow: three verify steps that could not fail

## The three masks, stacked

Steps 2-4 of `daily-picks-snapshot.yml` each carried `continue-on-error: true`, `|| true` on the curl, `|| echo`
on the python pipeline, and an `if d.get('ok'):` block with **no else branch**. Step 1 in the same file was
already correct — the file contradicted itself.

## Measured, not asserted

Every step's shell block was extracted and executed under bash with a stubbed `curl` serving five canned bodies:

| response body | before (steps 2-4) | after |
|---|---|---|
| `{"ok":true, ...}` with rows | 0 | **0** |
| `{"ok":true, "picks":[]}` | 0 | **0 + `::warning::`** |
| `{"ok":false,"error":"db unavailable"}` | 0 | **1 + `::error::`** |
| empty body | 0 | **1 + `::error::`** |
| `<html>502 Bad Gateway</html>` | **0** | **1 + `::error::`** |

A 502 HTML page served in place of JSON was reported as success by all three steps.

## The latent crash the masks were hiding

With the masks gone, the wins step failed on **valid** data:

```
KeyError: 'algorithm'
  print(f'  {w["symbol"]:10s} ... {w["algorithm"]}')
```

A win row without an `algorithm` key raised and killed the check. Under `continue-on-error` + `|| echo` that had
always looked like a pass. Every field is now read with `.get(default)` and numbers coerced with `float(... or 0)`,
so one malformed row degrades the print instead of failing the gate.

Escaping trap worth recording: the original `${...:.2f}` form cannot survive the layers — a `$` inside a YAML block
inside a shell double-quoted `python3 -c` is a `bad substitution`. It was removed.

## Threshold choice

The gate fails on the **contract** (`ok:false`, transport failure, unparseable body) and only *warns* on `ok:true`
with zero rows. Measured live before choosing: `action=crypto` 3 picks, `momentum` 15, `wins` **0**. Failing on zero
would have reddened the workflow on the day it landed, and a quiet week is not a broken build.

## Validated on main

Run **`48467698818`** = success, real values:

```
Snapshot time: 2026-12-09 22:52:51
Total:        21
3 active crypto signals
30d: 0 trades, 0% WR
15 high-conviction signals (strength 70+)
##[warning]no winning trades in 7d
```

That warning is the proof the change works: the step distinguishes empty-but-valid from broken, which is exactly
what the removed `|| echo` erased.

## Corpus effect

| | before | after |
|---|---|---|
| Q7 findings (repo) | 21 | **18** |
| blocking violations | 28 | **25** |
| aggregate score | 96.9 | **97.1** |

`--check` against the pre-change baseline returned `0 NEW`, so removing three findings masks nothing; the baseline
was regenerated 28 -> 25 afterwards.

## The financial observation, not just the CI one

`30d: 0 trades, 0% WR` and `0 winning trades in 7d` are the real numbers behind this feed. The endpoint answers and
the snapshot holds 21 picks, but there is no closed activity to score. That is consistent with the closed-book
measurement already in the corpus (n=3,500, mean -0.311%, WR 39.6%): the pipeline produces signals, not results.
