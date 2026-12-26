# Review: asterdex-paper-trading

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 52002730229 (2026-12-26 15:15:41 EST)
**Verdict: RED (job timeout kills a hung FTP deploy)** · batch 93 (T398)

## Evidence

```
2026-12-26T20:16:54.8137055Z ##[endgroup]
2026-12-26T20:28:00.8536768Z ##[error]The operation was canceled.
2026-12-26T20:28:01.0841062Z Terminate orphan process: pid (2949) (lftp)
2026-12-26T20:28:01.1010213Z Terminate orphan process: pid (2950) (lftp)
```

## What it did

Steps 1-8 succeeded (scanner 6 s, dashboard data, commit results). Step 9 `Deploy dashboard to FTP` started 20:16:54Z and never returned: the job carries `timeout-minutes: 12`, so at 20:28:00Z GitHub cancelled it and had to kill the orphaned `lftp` processes. The deploy step itself has no timeout; `set net:timeout 30` inside the lftp script did not bound it.

This is the pattern, not one bad run: 4 of the last 5 main runs (52002730229, 51995645750, 51981150591, 51973830405) were CANCELLED at ~12 m 23 s, while the one success 51988458684 (18:16Z) finished in 1 m 44 s with the FTP deploy taking 21 s (18:17:50 -> 18:18:11).

## Caveat

The hang is on the FTP host (the 50webs box), not in the YAML, so it may be intermittent: at 21:00Z this host resolves both findtorontoevents.ca and mysql.50webs.com again. Either way the workflow burns 12 minutes per run and ends CANCELLED, which is a red outcome even when the scanner part is healthy.

## Next run must show

`Deployed to: https://findtorontoevents.ca/findstocks/trading/` and a success conclusion in a few minutes - or the lftp step failing fast with its own timeout instead of running into the job cap.
