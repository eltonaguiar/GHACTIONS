# 2026-12-10T08:15Z — `/audit` fetched its 28 MB payload five times per visit

## The measurement (Chrome, live page, settled)

```
resource entries matching dashboard_data:  5
each: transfer 1,237 KB   decoded 28,202 KB      (gzip works: 28,878,457 -> 1,266,127)
start times: 395 / 440 / 441 / 441 / 1,745 ms
DOMContentLoaded 442 ms   load 448 ms   JS heap 120 MB
```

**Five fetches of the same 28.2 MB document — about 141 MB of JSON parsed on one visit.**

Transfer was never the problem: the server serves `Content-Encoding: gzip` at 22.8:1. The cost is repeated download, parse
and memory, and it is self-inflicted.

## Why

```js
fetch('data/dashboard_data.json?' + Date.now())                                // template.html:972
await fetch('data/dashboard_data.json?' + Date.now(), { cache: 'no-store' })   // template.html:3419
```

`?Date.now()` makes every request a unique URL; `cache: 'no-store'` forbids reuse outright. The server's
`Cache-Control: public, max-age=300, must-revalidate` can never apply, so every consumer - and every reload - pays again.

## Shipped (PR #1935)

One single-flight loader shared by both call sites; it caches the promise, resets it on failure so a later call retries, and
leaves the embedded-payload fallback and `setAuditDataSource` reporting intact. Staleness is bounded by `max-age=300`, and
the page already compares `generated_at`.

**Verified before merge:** all 19 inline `<script>` blocks pass `node --check`; no `?Date.now()` or `cache: 'no-store'`
remains for this document; the loader is defined before both call sites.

**Validation pending:** regen dispatch `48500562124` (63-125 min) rebuilds `/audit` from the new template. The check is one
number - resource entries for `dashboard_data.json` on a fresh load must be **1**, not 5. Until that measurement exists this
is a shipped change, not a verified improvement.

## The payload itself, measured

`picks` is 25.2 MB of the 28.9 MB document:

| slice | rows | bytes | note |
|---|---|---|---|
| `picks.active_raw` | **4,897** | 13.12 MB | `_gate_passed: False` on **all 4,897** |
| `picks.recent_closed` | 3,500 | 12.01 MB | |
| `picks.active` (rendered by default) | 9 | 0.06 MB | |

`active_raw` is the pre-gate pool: 4,897 rows but only **417 distinct (symbol, direction)** pairs - LINKUSDT LONG alone
appears 176 times, AVAXUSDT 168, ADAUSDT 162 - kept for a "show-all" toggle whose own comment describes the pool as "~170
picks". Thirteen megabytes exist to render a debug view at 29x the size its author expected.

Capping or splitting it is a product decision: `active_raw` has 272 references across the repo, and the honest options are
(a) cap to top-N by score plus a count, (b) move it to a second document loaded on demand, or (c) leave it. This cycle only
stopped paying for it five times.

## Meme scanner, reconciled

`check_verdict_consistency.py` flagged `meme-scanner-v2` as `GREEN_VERIFIED` in INDEX against defect verdicts in its
reviews. A peer promoted it in `b0474728`; I re-verified the evidence rather than inheriting it and wrote
`WORKFLOWS/meme-scanner-v2/reviews/REVIEW-EVIDENCE-2026-12-10.md`, which also **corrects the promotion's reading**:
`total_scans = 133` counts scans that produced a winner (`COUNT(DISTINCT scan_id) FROM mc_winners`), not scans performed -
`action=scan_log` shows 20 scans with 3 having a winner, latest 07:49:27, best score 68 against a 70 gate.
