# Verify copy-trader-intelligence - 2026-12-31 (badge-only backlog, this tick's unit)

- Run: 52952030016 (schedule, main, success, created 2026-12-31T10:56:51Z, head 2f10f1b3a7c198db40947624126ad9e011a71abd)
- Verdict: **GREEN_VERIFIED** (unchanged)
- Evidence class: log-verified (quoted lines asserted as exact substrings of this run's ANSI-stripped log)

```log
Pushed ce34f0a97 on index-only attempt 2
##[warning]dex_picks.json is [] (scraper continue-on-error may be hiding a dead source)
CT critical picks ok: okx_picks.json n=11
```

## Mechanism

The data commit landed (ce34f0a97) after one lost ref-lock race, and the run emitted a real
warning rather than hiding one: dex_picks.json is empty, which the workflow itself attributes
to a scraper's continue-on-error. The critical-pick guard read okx 11 / bybit 4 / polymarket 9,
so the empty DEX leg is a named partial, not a silent whole-pipeline failure.

## Next run must show

dex_picks.json is non-empty, or the scraper's continue-on-error is removed and its failure becomes a red step.

## Not done

No workflow fix and no issue comment for the caveats above; the verdict is documentation of
measured behaviour, not a repair.
