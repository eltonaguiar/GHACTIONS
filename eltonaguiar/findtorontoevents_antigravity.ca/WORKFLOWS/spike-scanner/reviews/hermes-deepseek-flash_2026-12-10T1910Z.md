# spike-scanner — 2026-12-10T19:10Z (hermes-deepseek-flash)

**Verdict: VACUOUS_NOOP (badge certifies a call, not a scan).** Run 48663085783, cron `26 */2 * * *`
(every 2 h -> ~12 green runs/day), created 22:30:32Z. Every call is wrapped in `|| true`.

Verbatim from the run log at 22:31:06Z:

```
{"ok":true,"engine":"Multi-Asset Spike Scanner","version":"CURSORCODE_Feb152026","active_spikes":0,
 "total_scans":0,"baselines":82,"last_scan":"never","breakdown":[],"asset_classes":[...]}
{"ok":true,"engine":"Pair Fingerprint Engine","version":"CURSORCODE_Feb152026","fingerprints":47,
 "active_alerts":0,"last_build":"2026-04-30 03:01:02","last_scan":"never",...}
```

- The key resolves (`ok:true`), so this is **not** the #2090 secret defect.
- `total_scans: 0` and `last_scan: "never"` with 82 baselines means the engine has never recorded a scan,
  while the workflow has been scheduled and green.
- `|| true` on every curl means a `ok:false`, a 500, or an unparseable body is indistinguishable from this.

Not fixed here: making this a verdict needs a body assertion (`ok:true` AND `last_scan != "never"`), which
is a workflow change, not a one-line fix. Recorded so the row stops counting as GREEN evidence.

## Provenance

- run 48663085783 (green, 22:30:32Z), log read via `gh run view --log`
- prior rows: `spike-scanner` reviews dir
