# 2026-12-10T08:45Z — 724 production strategies have no backtest coverage, and that is now visible

## The silence

`tools/cross_db_consistency.py` only failed in the vacuous case (`n_matched == 0` with orphans). With orphans present and a
non-empty match set it logged one INFO line, exited 0, and the workflow read green.

## Fixed (PR #1945, validated on main)

```
$ … cross_db_consistency
INFO Cross-DB audit done. Orphaned live strategies: 724
##[warning]724 production strategies have no backtest coverage (matched=419, generated 2026-12-10T08:43:23Z)
```

Run `48507155070`: `completed success`, with the annotation on the page.

A warning, not an error - missing backtest coverage is a data-quality backlog, not a runtime failure, and `::warning`
appears without reddening the job. `--max-orphans N` lets a caller opt into exiting 1 above a threshold.

Verified shapes: 668 orphans -> warning; 0 orphans -> `no orphaned live strategies (matched=412)`; missing summary -> no
crash.

## What the number says

**724** live strategies have no backtest coverage against **419** matched - roughly 63% of the live strategy surface is
untested by the backtest database. The corpus recorded 668 earlier today, so the gap is growing while the audit reads
green.

Rows still defect-verdict after this pass: `alpha-engine-live` (sportsbet 1045; code fix shipped in #1940, GRANT still
missing), `worldclass-pipeline` (MySQL 1045 on a host-scoped grant, a rejected FRED key, and `POST ingest_regime: Missing
market data` - all credential/environment), `ops-ftp-names` (write/delete probe with `set +e` and TLS verification off),
`genome-daily-pipeline` (host-side 530; third attempt made reachable in #1943, verification queued), and `cross-db-audit`
itself (visible now, still exit 0 by design).

## Deploy status for the payload fix

Unchanged from the previous cycle: the in-flight regen `48495973009` (sha `f859a9b4`) predates #1935, and the queued
`48504566889` (sha `2f9a80e2`) carries the loader - verified in the template at that commit. The live page still serves the
five-fetch version until that queued run finishes and deploys.
