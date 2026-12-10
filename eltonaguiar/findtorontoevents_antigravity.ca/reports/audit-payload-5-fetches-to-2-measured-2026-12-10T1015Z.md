# 2026-12-10T10:15Z — `/audit` went from five payload fetches to two, measured in a browser

## The deploy finally landed

Run `48504566889` (sha `2f9a80e2`, `completed success`) deployed the shared loader from #1955. Verified against the live
document before measuring: `function loadAuditDashboardData` present, `dashboard_data.json?' + Date.now()` absent,
`fetch('data/dashboard_data.json')` present, no `no-store` on the payload fetch.

## Measured

| metric | before | after |
|---|---|---|
| payload requests | 5 | **2** |
| payload decoded | ~5 x 28 MB | 40.7 MB |
| JS heap | ~120 MB (reported in the fix comment) | **48.9 MB** |
| DOMContentLoaded | >5 s (one `Runtime.evaluate` timed out mid-parse) | **601 ms** |
| load event | - | **676 ms** |

The page shell renders in **676 ms** now. Before, the browser measurement at cycle #320 timed out at 5 s and only rendered
the title at 10 s.

## The second request was a freshness banner

Resource timings showed:

```
/audit/data/dashboard_data.json                     1,106 KB   706 ms
/audit/data/dashboard_data.json?_=1796897518200     1,106 KB  1533 ms
```

`audit_dashboard/dashboard_freshness.js` fetches every tracked source with `url + '?_=' + Date.now()` and
`cache: 'no-store'`, and its registry includes `data/dashboard_data.json` - read only for `generated_at`. So the banner
downloaded and parsed a second full copy of the payload to read one field.

**#1976** delegates that single source to `window.loadAuditDashboardData()` when present; every other source keeps its own
timeout + `no-store` fetch, which is correct for small files that change independently.

Verified: `node --check` rc 0, and the guard regex matches only the payload URL (not `edge_stability_index.json`,
`money_ready_verdict.json`, `theory_tracker.json`, or a `.bak` name). Success condition after the next regen:
`payload_requests: 1`.

## Why this mattered

The corpus already recorded that gzip transfer was never the problem (1.27 MB on the wire, 22.8:1) - the cost was
client-side parsing of 28.9 MB. Five copies is ~145 MB of JSON parsed per visit; two is ~58 MB; one will be ~29 MB. All of
it was duplicate work, none of it changed the numbers on the page.
