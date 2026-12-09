# Review: weekly-filter
**Verdict: SILENT_FAILURE (announced skip)** · Run id **47764312717** (schedule, weekly Mon 06:01, 0.8 min)
## The weekly filter did not run
    ##[warning]weekly filter skipped - missing input .../au...
The input file the filter needs is absent from the runner, so the step warns and continues. The job is green; the weekly real-money filter produced nothing.
## Dimension checks
- **Performance**: 0.8 min to reach a skip.
- **Caching**: none, installs `-r requirements.txt` + `yfinance pandas numpy requests` (reasonable cache candidate, but pointless while the job skips).
- **Skipped runs**: 20/20 success.
## Recommendation
If the input is produced by another workflow, assert it exists and fail with the producer's name; a permanently-missing input is not a transient condition.
