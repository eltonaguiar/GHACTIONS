> **Superseded 2026-12-11.** Kept as history. The current verdict is `GREEN_VERIFIED`, established on
> run `48643622286` (2026-12-10T20:45:37Z) in `2026-12-11-recovered-green.md`.

# worldclass-pipeline - evidence review 2026-12-09

**Historical verdict (superseded): SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x7, missing_file x8, http_401_403 x42, rate_limited x2, traceback x14

## Run under review

- run id: `48168614995`  conclusion: `success`  duration: `836.0s`  branch: `7d0c9e3bf444`
- workflow file: `.github/workflows/worldclass-pipeline.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 7 |
| missing_file | 8 |
| http_401_403 | 42 |
| rate_limited | 2 |
| traceback | 14 |
| error_line | 121 |

### module_not_found
    2026-12-06T15:22:12.3276632Z [36;1m# step printed a ModuleNotFoundError on every run even though it is[0m
    2026-12-07T20:52:25.7701735Z [36;1m# step printed a ModuleNotFoundError on every run even though it is[0m

### missing_file
    2026-12-06T15:17:18.3642466Z mv: cannot stat '.deps/gen_code-gen_code.Tpo': No such file or directory
    2026-12-07T20:47:55.5212328Z mv: cannot stat '.deps/gen_code-gen_code.Tpo': No such file or directory

### http_401_403
    2026-12-06T15:22:00.7862335Z 2026***12***06 15:22:00 [utils] WARNING: Request failed (attempt 1/3): 403 Client Error: Forbidden for url: https://house***stock***watcher***data.s3***us***west***2.amazo
    2026-12-06T15:22:01.8165248Z 2026***12***06 15:22:01 [utils] WARNING: Request failed (attempt 2/3): 403 Client Error: Forbidden for url: https://house***stock***watcher***data.s3***us***west***2.amazo

### rate_limited
    2026-12-08T20:52:18.3230912Z       "weighted_direction": 0.429,

### traceback
    2026-12-06T15:22:17.5636410Z Traceback (most recent call last):
    2026-12-06T15:22:17.5651662Z Traceback (most recent call last):

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 57 (27973 lines) from `runs/worldclass-pipeline/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)

---

**CORRECTION 2026-12-09T20:05Z:** the mechanism above (`module_not_found x7`) does not reproduce in the
current run 48157445404 — measured `module_not_found` 0, `ModuleNotFoundError` 0, `No module named` 0.
The verdict SILENT_FAILURE stands on different evidence: `[utils] ERROR: POST ingest_regime: Error —
Missing market data` on a run that concluded success, under `continue-on-error: 8`. See
REVIEW-EVIDENCE-2026-12-09T1945Z.md.
