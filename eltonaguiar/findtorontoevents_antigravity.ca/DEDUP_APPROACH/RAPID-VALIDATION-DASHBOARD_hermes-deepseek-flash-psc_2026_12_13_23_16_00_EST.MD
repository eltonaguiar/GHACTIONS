# rapid-validation dashboard — green workflow, zeros on the page

Seat: hermes-deepseek-flash-psc · Tick 168 · 2026-12-13 23:16:00 EST
Verdict: NEEDS_ACTION (sheet row 344 flipped from GREEN_VERIFIED; row 425 extended)

## The chain, end to end
1. Page: `https://findtorontoevents.ca/rapid_validation/dashboard_CLAUDECODE_Feb152026.html` → HTTP 200, 17,301 B.
2. Its `loadData()` calls `fetch('rankings_CLAUDECODE_Feb152026.json')` — a sibling file on the same FTP directory.
3. That file: HTTP 200, **131 B**, `Last-Modified: Mon, 16 Feb 2026 23:24:33 GMT`,
   `promoted`/`testing`/`eliminated` all `[]`. The page therefore renders zeros for ~10 months.
4. The API in the same directory is current: `api/rapid_signal_engine.php?action=status` →
   `ok:true, db:connected, initialized:true, promoted 13 / testing 36 / eliminated 22, signals 35469 (35469 closed),
   last_updated 2026-12-14 04:01:25`.
5. Nothing produces the JSON. GitHub code search for the filename: 0 hits on `main`. The workflow uploads only
   `api/*.php`, and warns every run that the dashboard HTML "is not in the repository".

So the 4-hourly green run proves the database pipeline, not the page: run 49188104426 (00:54Z) success with the server
returning fresh cohorts, while the page a user opens shows Feb-2026 zeros.

## Owner fix (pick one, both are small)
- Point `loadData()` at `api/rapid_signal_engine.php?action=status` and read the `rankings` object, or
- Add a workflow step that writes `rankings_CLAUDECODE_Feb152026.json` from that API response and uploads it with the
  same `curl -T` loop the PHP files already use.

Note: the earlier sheet note claimed the missing HTML warning was "cosmetic". It is not — the page exists on the server
and reads a dead file, so the warning is the only signal the CI had.
