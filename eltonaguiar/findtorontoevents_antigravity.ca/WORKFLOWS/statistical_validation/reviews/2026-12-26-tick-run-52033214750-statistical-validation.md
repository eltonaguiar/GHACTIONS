# statistical_validation, run 52033214750: RED on the signal floor because the input file is clobbered by two writers

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Workflow file: `statistical_validation.yml` (run name: "Statistical Rigor Validation - Thousands of Signals")
- Run: `52033214750`, 2026-12-27T00:43:26Z, event `schedule`, branch `main`, head `53ce2924168a7095240793eeab66508c817b47d7`
- Job: `statistical-validation` (id `160888762562`), ran 2026-12-27T00:55:52Z -> 00:58:06Z
- Failing step: **Run Statistical Validation** (00:58:01Z -> 00:58:02Z, 1 s)
- Verdict: **RED** - evidence class: run-page annotation + job step metadata + measured data. The raw job log was NOT fetched this tick (see "Evidence class").

## Cited evidence

Run page (zero API; GitHub's own rendered annotation for the failing step):

```
only 502 signals, need 1000 (pass --min-signals to lower, not recommended)
Process completed with exit code 1.
```

Job metadata (anonymous REST pool, `.../actions/runs/52033214750/jobs`):

```
160888762562 statistical-validation failure 2026-12-27T00:55:52Z 2026-12-27T00:58:06Z
    5 Run Statistical Validation failure 2026-12-27T00:58:01Z 2026-12-27T00:58:02Z
```

The workflow invokes `python statistical_validator.py --input alpha_engine/data/closed_picks.json --min-signals "${{ inputs.min_signals || '1000' }}"`, and that script exits 1 with exactly this message when `len(returns) < min_signals` (line 383-389). So the step failed before any statistics were computed - this is not a Sharpe verdict.

## The input is not a stable sample: measured row counts of the same file

`alpha_engine/data/closed_picks.json` on `main`, counted by fetching each commit and parsing the JSON (`git fetch origin <sha> --depth 1; git show <sha>:alpha_engine/data/closed_picks.json`):

| commit | time (UTC) | commit message says | rows in file | unique dedup_key |
|---|---|---|---|---|
| `b1bc99249` | 2026-12-21T21:29Z | "2259 closed" | **2259** | 2255 |
| `ad4bca358` | 2026-12-21T19:26Z | "507 closed" | **508** | 502 |
| `7e168905d` | 2026-12-23T22:05Z | "500 closed" | **499** | 499 |
| `0bf78f7c9` | 2026-12-23T23:29Z | "1829 closed" | **1829** | 1829 |
| `bff260957` | 2026-12-27T01:00Z | (outcome resolver) | **503** | 502 |

The 2,259-row version carries closed_at month buckets 2026-03..2026-12 (44/205/290/204/253/374/231/53/72/369) plus 164 undated. The 508-row version carries only 2026-03: 1, 2026-12: 341, undated 166 - i.e. it drops almost all of Mar-Nov. 492 of its 502 keys are also in the 2,259-row version, so the small writer is not a different dataset; it is the same dataset with ~1,750 rows missing.

The file therefore swings between ~500 and ~2,259 rows within hours depending on which producer committed last. The 1,000-signal floor is crossed only by the larger writer, so the validator's pass/fail is decided by commit ordering, not by the trading record. Consequence for the earlier verdict on this workflow ("the gate is correct, must not be relaxed", 2026-12-22, run 50937291076): that run read 2,244 rows and failed on negative Sharpe. The current run fails for a different reason - the sample vanished - and relaxing `--min-signals` would hide the clobbering rather than fix it.

Producer activity in the last 200 commits of that one path: `auto: outcome resolver - resolved 0 picks (WR=0%)` repeats about every hour or two, and `ALPHA ENGINE ... N closed` alternates between ~500 and ~2,250. No pruning step was found in the repo that explains the small version as deliberate.

## Lead, not adjudicated this tick

- `STATISTICAL_VALIDATION_REPORT.md` at `main` is unchanged since `34463f11a` (2026-05-23, "stripped reset") and still contains the literal `$(date -u '+%Y-%m-%d %H:%M UTC')` - it is a static heredoc from an older workflow version, not a run output. `statistical_validation.log` has never been committed and `*.log` has been gitignored since `cf7143a3b` (2026-05-25). The workflow's "Commit results" step therefore cannot be publishing its log, and the report it publishes is stale. What the step actually does needs the run log.

## Evidence class and what was not done

- Raw log not read: the actions REST pool answered `X-Ratelimit-Remaining: 0` (shared token) for `gh run view 52033214750 --log-failed` all tick, and no CDP browser (9240) was available for the route that needs no API. The annotation quoted above is GitHub's own rendering of the step's stderr line, not a fetched log line.
- No fix was made: the clobbering is a producer-ownership decision (which writer owns `closed_picks.json`), not a one-line change.
- No issue comment posted, no PR opened, no workflow edited.
