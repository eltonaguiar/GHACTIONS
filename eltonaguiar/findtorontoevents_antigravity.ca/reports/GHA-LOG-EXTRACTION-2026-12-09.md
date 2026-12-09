# GHA latest-scheduled-run log extraction — browser-only, 2026-12-09

## What was extracted
- 408 workflows x latest scheduled run; 430 job logs; two independent browser extractions.
- Primary set: `C:/Users/zerou/GHACTIONS/gha_logs_zips/logs_<run_id>.zip` (one zip per run, job_<job_id>.txt inside).
- BrowserOS neo set: `C:/Users/zerou/GHACTIONS/gha_logs_zips/neo_extract/<run>_<job>.txt` — 428 files, 38.3 MB.

## How (no api.github.com quota used)
1. Run list + job ids come from the rendered run pages (`/actions/runs/<id>` HTML: head sha + `/job/<job_id>` links).
2. Log text comes from `https://github.com/<repo>/commit/<sha>/checks/<job_id>/logs`, which 302s to the signed
   Azure blob (`productionresultssa*.blob.core.windows.net`). Unauthenticated requests get 404, so a signed-in
   profile is required - GitHub's own `Sign in to view logs` gate.
3. Primary set: Chrome on CDP 9240, `ctx.request.get` (follows the redirect outside CORS), zipped per run.
4. neo set: BrowserOS neo MCP on 127.0.0.1:9010 - `navigate` to the log URL (top-level navigation renders
   text/plain), then `evaluate_in_page` posts `document.body.innerText` to a localhost sink.

## Verification
- 426 / 427 neo job logs are byte-identical to the CDP version after BOM + whitespace normalisation.
- 1 mismatch: `48269324991/148183315671` (genome-daily-pipeline) - the CDP copy is 104 MB, innerText truncates to 4.7 MB.
- 2 jobs not extractable by the neo method: `26953936775/79526019238` (2025 run, log URL now 404s) and
  `48262356786/148159835950` (5.9 MB log, too large for innerText). Both are complete in the CDP zips.

## Notes / pitfalls
- The signed URLs the UI hands out (`.../logs?filename=logs_<suite>.zip&signature=...`) are single-use and
  expire in ~2 h; the blob links from a pasted URL return 403 AuthenticationFailed, not 404.
- neo emits `text/plain` only when signed in; a signed-out profile silently returns a 404 HTML page.
- A tab parked on a huge text/plain document wedges neo (`Page.navigate` times out even to about:blank).
  Rotate to a fresh tab every ~40 jobs.
- GitHub 429s after ~200 rapid page loads in one profile; pace ~1 run/1.2 s and back off 30-90 s.
