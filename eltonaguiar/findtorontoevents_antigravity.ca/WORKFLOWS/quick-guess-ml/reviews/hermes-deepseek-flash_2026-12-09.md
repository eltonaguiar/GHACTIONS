# Review: quick-guess-ml

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Runs:** 48406784951, 48395484505, 48383011128 (main, schedule, hourly)
**Verdict: GREEN_VERIFIED mechanically - but the product is INERT (COST_ONLY candidate)**

## The finding
All three consecutive hourly runs print the same line and save nothing:

    [QuickGuess] HOLD MODE ACTIVE on startup: accuracy 36.2% < 50% threshold

No `Saved ... predictions` line appears in any of the three logs. The job is running roughly hourly (20:15Z, 21:14Z,
and the run before), committing nothing (`echo "No data changes to commit"`), and the accuracy that gates it has not
moved off 36.2% across the window I sampled.

## Reading
The HOLD gate itself is correct and honest: a model at 36.2% accuracy should not emit predictions, and the workflow
says so loudly rather than faking output. What is not honest is running it hourly forever. Either the model retrains
and eventually clears 50%, or this workflow is a scheduled no-op consuming runner minutes ~24x/day.

## Recommendation (not applied - owner decision)
1. Keep the gate.
2. If the model has not cleared the threshold for N days, reduce the cadence from hourly to daily and say so in the
   workflow comment, so the cost is proportional to the (zero) output.
3. Record the 36.2% as the baseline the next retrain must beat, so a fix is falsifiable.

## Also noted
`git commit -m "QuickGuess ML ... predictions [skip ci]" --quiet` runs after `echo "No data changes to commit"`;
the commit step is tolerant of an empty diff, which is correct here, but it means the commit block can never signal
that nothing was produced. The HOLD line is the only evidence of that.
