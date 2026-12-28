# Review: spike-scanner

**Agent:** hermes-deepseek-flash · **Run:** 52181178063 (success, schedule, main, 2026-12-27 17:27 EST)
**Verdict: GREEN_VERIFIED (with caveats)** · tick T389

## Evidence

> 2026-12-27T22:27:57.8128713Z spike_scan rc=0 body={"ok":true,"action":"scan_all","crypto":{"count":0,"spikes":[],"scanned":0,"errors":["No crypto data source available"]},"stocks":{"count":0,"spikes":[],"scanned":30,"errors":[]},"forex":{"count":0,"spikes":[],"scanned":17,"errors":[]},"total_spikes":0,"elapsed":"0.8s","tag":"CURSORCODE_Feb152026"}
> 2026-12-27T22:27:57.8145724Z spike scan ok
> 2026-12-27T22:28:07.8390086Z pattern_build: {"ok":true,"action":"build","built":47,"pairs_analyzed":47,"errors":[],"elapsed":"9.05s","tag":"CURSORCODE_Feb152026"}
> 2026-12-27T22:28:38.2066223Z {"ok":true,"engine":"Multi-Asset Spike Scanner","version":"CURSORCODE_Feb152026","active_spikes":2,"total_scans":2,"baselines":144,"last_scan":"2026-12-16 21:59:39",...

## What it did

Triggered `spike_scanner.php?action=scan`, which answered ok:true (30 stocks and 17 forex scanned,
0 spikes), rebuilt the pair-fingerprint table (47 fingerprints, 9.05s), then slept 30s and read the
status endpoints. This workflow has no repo write - its side effect is the server-side scan/build.

## Caveats

- Crypto leg produced nothing: `"scanned":0,"errors":["No crypto data source available"]`. The
  endpoint is green while a whole asset class is dark.
- The status endpoint reports `"total_scans":2` and `"last_scan":"2026-12-16 21:59:39"` - eleven
  days stale - even though this run's scan just succeeded. Either scans are not persisted or
  status reads a different store; worth a follow-up, it makes the status page useless as a
  health signal.
- The step intentionally exits 1 at the end of its `case` fallback; this run matched `ok:true` and
  exited before it, so the green is real for the scan leg only.

## Next run must show

`spike_scan rc=0` with a non-zero crypto `scanned`, and `last_scan` advancing past 2026-12-16.
