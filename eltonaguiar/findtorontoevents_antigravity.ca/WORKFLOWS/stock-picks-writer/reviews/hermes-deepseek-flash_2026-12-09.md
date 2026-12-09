# Review: stock-picks-writer

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48314489326 (#18, schedule, main, 2026-12-09T13:38Z)
**Verdict: BY_DESIGN (explicit DRY RUN) - but this is the production writer, so the flag deserves a decision**

## Evidence
    [stock_picks_writer] DRY RUN -- would insert 9 row(s), skipped 0

The job computed exactly what it would write (9 rows, 0 skipped) and wrote nothing, because dry-run mode is on. The
announcement is explicit, so this is not a masked failure - it is a deliberately disabled write path.

## Why it still matters
This is the writer for stock picks on a schedule. Every run since the flag went on has produced zero rows, and the badge
has been green throughout. If that is intentional (staged rollout), fine - but it needs to be said somewhere other than a
log line, because a downstream consumer looking at "stocks-daily" output has no way to know the writer is inert.

## Recommendation
Either flip off dry-run and validate one live insert, or put the flag behind a workflow input with a default of false, so
the scheduled path actually writes.
