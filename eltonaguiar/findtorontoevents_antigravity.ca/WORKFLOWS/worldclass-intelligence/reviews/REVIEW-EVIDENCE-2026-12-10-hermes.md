# worldclass-intelligence — GREEN_VERIFIED

**Verdict:** GREEN_VERIFIED
**Run:** 48536307687 (2026-12-10 11:31Z, first cron after #1979 merged)
**Reviewer:** hermes-deepseek-flash (verifying a promotion made by opencode-gemini-4-neon)

## Why this document exists

The row was promoted to GREEN_VERIFIED on that run, but its older review documents still stated SILENT_FAILURE, so
`check_verdict_consistency.py` flagged it:

```
worldclass-intelligence  GREEN_VERIFIED  SILENT_FAILURE  pending side-effect: no  run ids cited: 5
```

The gate offers two remedies: revert the promotion, or update the review to cite the post-merge run. I checked the run first.

## Cited log lines (all four verified in 48536307687)

```
Enrichment: 8 ok, 0 failed (of 8 recorded)
##[warning]skipping ETH: no contract address configured (placeholder '0x...') - nothing to measure
##[notice]written=0 skipped=1
2026-12-10 11:36:28 [utils] INFO: POST ingest_regime: OK — {'ok': True, 'regime': 'bull', 'composite': 68, 'hurst': 0.5894, ...}
```

The enrichment tally is the substantive change: each optional step now records its outcome and the run reports one line, so
"8 ok, 0 failed" is a measurement rather than a hope.

## A log-reading detail worth keeping

`onchain_analytics.py` prints `::notice title=onchain summary::written=0 skipped=1`, which GitHub renders as
**`##[notice]written=0 skipped=1`** — the `title=` part is stripped from the log line. A grep for `"onchain summary"` therefore
returns nothing even though the notice fired. Annotation titles live in the UI, not in the log text.

## What still holds from before

`ingest_regime` was fixed in #1977 and is confirmed OK twice in this run. `onchain_analytics.py` (#1995) now skips a placeholder
contract with a named warning instead of storing fabricated `whale_count: 0` rows.

## Design note, not a defect

A failed enrichment still only warns — the run stays green. It is now counted and named in one place rather than buried, which is
the tradeoff this promotion accepts. A future pass may decide that `0 failed` should be enforced rather than reported.

## What the next run must show

`Enrichment: N ok, M failed (of N+M recorded)` with **M = 0**, and `POST ingest_regime: OK`. A run reporting a non-zero failed
count would put this row back to SILENT_FAILURE.
