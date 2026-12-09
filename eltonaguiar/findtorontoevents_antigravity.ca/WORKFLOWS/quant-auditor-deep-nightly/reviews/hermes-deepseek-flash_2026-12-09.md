# Review: quant-auditor-deep-nightly

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48247567271 (#202, schedule, main, 2026-12-09T06:55Z)

## Evidence, including the contradiction
    [main 7d674275] chore(audit): quant-auditor-deep nightly 2026-12-09 [skip ci]     <- commit created
    Successfully rebased and updated refs/heads/main.
    [ "$_pushed" = "1" ] || echo "::warning::quant-auditor push failed after 5 rebase-retry attempts (concurrent main update) — will retry next run"
    ##[warning]quant-auditor push failed after 5 rebase-retry attempts (concurrent main update) — will retry next run

So: the commit exists locally, the rebase succeeded, and the push still lost after five attempts - the workflow says so
and stays green.

## Why it is a PARTIAL_PUBLISH rather than a GREEN
Everything downstream reads git, and the audit never reached it. The `::warning` is the right instinct, but a nightly
audit that silently did not publish is indistinguishable from one that published the same numbers as yesterday. If the
git copy is the consumer surface, this should be an `::error` (or a retry that continues until a bounded failure), not a
warning with "next run".
