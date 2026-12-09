# RETRACTION: both "zero-consumer" files have consumers — 2026-12-09 (wakeup 142)

Last cycle (wakeup 140) I reported that two files written 48 times a day are read by nothing, and named them as
cadence-cut candidates. **Both claims are wrong.** A full-repo code search finds live consumers for each.

| file | producer | consumers I missed |
|---|---|---|
| `quan_engine/data/market_analysis.json` | `quan-engine-live` | **`quan_engine/dashboard/index.html:426,1063`** fetches it at runtime from raw.githubusercontent; **`deploy-riseoftheclaw.yml:429`** copies it into `_site/quan_engine/data/`, i.e. publishes it to the live site |
| `STOCKS/competition/.regime_cache.json` | `regime-terminal` | **`regime_terminal/index.html:798`** fetches it at runtime; **`KIMI_RISEOFTHECLAW/ml_signal_ranker.py:224-225`** reads it as its regime source |

Both are dashboard feeds. Cutting either cadence would have frozen a live page — the exact optimisation a
consumer-check is supposed to prevent, arrived at by trusting a consumer-check that was itself broken.

## Why I got it wrong
My working checkout is **sparse**: `.github/workflows`, `tools`, `alpha_engine`, `audit_trail`, `audit_dashboard`,
`copy_trader_intel`, `genome`, `tests`. It contains **none** of `quan_engine/`, `regime_terminal/`,
`KIMI_RISEOFTHECLAW/`, `cross_aggregation/`, `quant_lab/`, `STOCKS/`. I searched that subset and reported a
repo-wide negative.

This is the third instance of one failure class in this audit, and the third disguise:
- the shallow clone claimed a file was newly created by me when it had six prior commits;
- `git merge-base --is-ancestor` said "not an ancestor" for a pair the compare API proves is ancestor→descendant;
- the sparse checkout says "no consumers" for files read by code it does not hold.

**A negative result from a partial view is not a negative result. It is an unanswered question.**

## A second trap in the same measurement
Even the raw count was misleading. Searching `regime_cache` returned **22** hits. Nineteen of them are a *Python
variable* of the same name (`regime_cache: dict[str, dict] = {}` in `regime_router.py`, `scanner.py`,
`position_sizer.py`, `strategy_genome.py`, …) — not the file. Searching the exact string `".regime_cache.json"`
returned **6**, of which 4 are real: the writer, the two readers, and the workflow.

So the rule is not "grep the filename", it is **grep the filename with its extension and its quote marks**, because a
bare stem matches a variable, and a variable matches 19 times while the file matches 4.

## What survives from wakeup 140
The `tv-paper-tpsl-watchdog` finding stands, and it stands *more* firmly: searching `tv_paper_positions_snapshot`
returns exactly 4 files — `tools/tv_paper_tpsl_audit.py` (reads it), `tv-paper-tpsl-watchdog.yml` (guards on it),
`AGENT_BUS.md` (documents it as an expected artifact) and a docs inventory. **Nothing creates it**, and it is not on
main. The documented expectation and the absent artifact are both real, which makes it a genuine handoff gap rather
than a broken workflow.

The annotation fix (`eeec7d95f`, `::warning ::` → `::warning::`) is unaffected.

## Corrected verdict on the 48-a-day cohort
**There are no zero-consumer cadence-cut candidates.** Every output in that cohort feeds one of: a runtime dashboard
fetch, a published page, or `active_picks.json` (4,101 references). The two exceptions are not consumer problems —
the watchdog is inert because its input is missing, and `ops-log-audit` is a diagnostic with no persistence.

That means the frequency argument for the 48/day cohort has to rest on **cost and queue contention** — the measured
ρ ≥ 1 (each run consumes slightly more than its 180-minute cadence, so the group is never idle) — and **not** on
"nobody reads the output". I would have recommended the wrong cut, on the wrong basis, with a confident number
attached.

## Rules this adds
1. *A negative from a partial view is not a negative* — say "not found in the paths I hold", never "no consumers".
2. *Grep filenames with extension and quotes* — a bare stem matches variables, and variables outnumber files.
3. *A consumer check that cannot see the consumers is worse than no consumer check*, because it produces a confident
   cut recommendation.
