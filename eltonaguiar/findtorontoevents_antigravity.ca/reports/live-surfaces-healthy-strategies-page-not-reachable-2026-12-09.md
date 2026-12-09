# Live surfaces are healthy; the artifact the canon protects is not reachable — 2026-12-09 (wakeup 18)

## Three false alarms, all mine
While checking whether the frozen hub had a user-visible effect I read three "defects" that were not
there. Each came from my own curl invocation, not the server:

| what I read | what was actually true |
|---|---|
| `/audit/` returns **200 with 0 bytes** | with a browser UA it returns **1,455,902 bytes in 0.17 s**. The server answers the default `curl` UA with an empty 200. |
| `/audit/data/dashboard_data.json` returns **200 with 0 bytes** | **29,598,157 bytes, 0.69 s**, `generated_at 2026-12-09T01:25:03Z` |
| strategies pages **404 everywhere** | still 404 with a browser UA — this one held (see below) |

**Rule:** `curl -o /dev/null -w %{size_download}` is not a safe probe on this host. Write to a file and
`ls -l` it, or compare `Content-Length` against bytes received, and always set a browser UA. I nearly
filed two "the audit page is broken" findings against a perfectly healthy Apache host.

## The real observation: nothing published consumes the strategy hub
The artifact whose values the whole anchor apparatus protects is `docs/strategy_hub/strategies.html` —
**4,423,761 bytes**. It references only GitHub blob URLs for itself. It is not reachable at any of:

```
findtorontoevents.ca/audit/strategy_hub/strategies.html            404
findtorontoevents.ca/strategy_hub/strategies.html                  404
findtorontoevents.ca/audit/strategies.html                        404
torontoevent.net/audit/strategy_hub/strategies.html               404
eltonaguiar.github.io/findtorontoevents_antigravity.ca/strategy_hub/strategies.html   404
eltonaguiar.github.io/antigravity_review_Nov192026/strategy_hub/strategies.html      404
```

and the review repo's landing page (156 KB) contains **no link matching "strateg"**.

**Caveat, stated plainly:** this is "not reachable at the paths I probed", not "not published". It may
be served from a path or directory I did not guess.

**Why it matters for the PC-09 decision:** the anchor canon, `anchor_canon.pin.json`, three tests and
the prose checker exist to keep a **repo artifact** consistent. Editing the canon cannot break a live
page — and equally, a canon edit cannot be validated against a live consumer. The safety argument for
moving slowly on 10.7 -> 9.4 is about internal consistency (3 of 4 anchors are price-only; PC-09 is
the outlier), not about user impact.

## Status
Validation run **48231151786** (head `14a6246f`, default-deny hub verdict): `in_progress` at **10
minutes** — normal; the previous exploration run took ~24 min end to end. The expected outcome is RED
with `hub blocked from commit`, because PC-09 still mismatches.
