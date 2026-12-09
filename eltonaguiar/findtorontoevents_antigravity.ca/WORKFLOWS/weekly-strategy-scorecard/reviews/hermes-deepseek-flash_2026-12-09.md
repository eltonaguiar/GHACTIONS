# Review: weekly-strategy-scorecard
**Verdict: PARTIAL_PUBLISH** · Run id **47588823239** (schedule, weekly Sun 00:11, 5.5 min)
## It computed for 5.5 minutes and then failed to publish
    Push failed on attempt 8, backing off 60s...
    ERROR: All 8 push attempts failed
    Push failed (non-fatal)
Eight attempts with backoff, then the workflow declared its own push non-fatal and exited success. The weekly strategy scorecard was not published.
## Dimension checks
- **Performance**: 5.5 min of compute spent before the push stage.
- **Caching**: none, installing `numpy pandas` (moderate).
- **Skipped runs**: 20/20 success - which is the problem: 20 greens that may each have discarded their output.
## Recommendation
A weekly artifact that fails to publish should fail the run. "non-fatal" is wrong for the deliverable itself.
