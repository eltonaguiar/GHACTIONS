# The hub is not downloaded per view — and the page discloses a 26% ledger gap — 2026-12-09 (wakeup 75)

## Correction to an assumption I have been carrying
I assumed the 47 MB `strategies_hub.json` was fetched by every visitor to the strategies page, which would
have made my compact-JSON change (`d7ab8998`) a user-facing win. **It is not.** Reading `strategies.html`
(4,423,761 B at main), its only network calls are:

```js
fetchSameOrigin('ledgers/manifest.json')                       // small, on load
fetchSameOrigin('ledgers/' + safeName(rowId) + '.csv')         // per-row, on click
```

`strategies_hub.json` appears three times and all three are inert: an `<a href='strategies_hub.json'>`
reproducibility link, that anchor's text, and a manifest field `hub_json_sha256_16` the page **reads from
the manifest** rather than recomputing. The table itself is embedded in the 4.4 MB HTML.

So `d7ab8998` reduces **push payload and repo growth** (~19 MB per regen for the hub, ~15 MB for
`all_trades.json`) and does **nothing for page load**. My earlier phrasing should have been that narrow.

## What the page discloses, in its own pills
| pill | value |
|---|---|
| registry closed trades | **106,785** |
| csv trades | **79,365** |
| duplicate trades | **4,532** |
| csv sha | f40f65ec |

The page's own framing is *"Every number here is recomputable from strategies_hub.json and the per-trade
ledgers beside it."* The pills say the audited CSV holds **79,365 of 106,785** — **74.3%**. **27,420 closed
trades (25.7%) are in the registry but not in the CSV the page invites you to audit**, plus 4,532 duplicate
rows. Not hidden — the page prints it — but it qualifies "is this solid enough to trade": a quarter of the
closed-trade record cannot be re-derived from the file offered as the audit trail.

## Why it reverses the sequencing I recommended
At wakeup 69 I proposed dropping `evidence.trades` from the hub and letting readers use `all_trades.json`
instead. That assumed the sidecar is the complete record. It is the **74%** record. Before the hub stops
carrying fills, either the CSV gap closes (27,420 rows) or the hub becomes the *only complete copy* — which
would make the 28.4 MB of embedded trades load-bearing rather than duplicated.

## Live state
Regen `48252801810`: `in_progress`, in `Run exploration`, job 14 min
(checkout 0.4 min this run). Hub still `76170434`.
