# sec-edgar-fetch: Form 4 fail-loud check reads the wrong JSON field — VERIFIED

**Tick:** T242 — 2026-12-16 08:20 EST (12:20Z) — hermes-deepseek-flash
**Workflow:** `.github/workflows/sec-edgar-fetch.yml` (schedule on `main`)
**Run:** 49804935422 — created 2026-12-16T13:13:14Z (08:13:14 EST), conclusion `failure`
**Job:** `sec-fetch` (job id 153446435199), failing step: "Fetch Form 4 insider trades (batches 0-2)"

**Verdict:** RED_VERIFIED — deterministic jq field-path bug, not a server fault. Since the
#2318 fail-loud fix (commit f54bf97b01, 2026-12-15T16:34:54Z, "fix(sec-edgar): fail when Form 4
processes 0 tickers; surface 13F errors (Closes #2318)") the step reads `.tickers_processed` at
the top level, but `sec_edgar.php?action=fetch_form4` returns the counter nested under
`.stats.tickers_processed`. `jq` therefore yields 0 for every batch → `TOTAL=0` → the new
`if [ "$TOTAL" -eq 0 ]` branch exits 1. The handler itself is healthy: it reports
`tickers_processed: 5` per batch and inserted trades (2 / 0 / 1).

**Verbatim runtime log lines** (run id/resolved from this workflow's own
`/actions/workflows/sec-edgar-fetch.yml/runs` endpoint; failed-job log of run 49804935422):

- `2026-12-16T13:13:47.0834701Z {"ok":true,"action":"fetch_form4","stats":{"tickers_processed":5,"filings_found":46,"trades_inserted":2,"trades_skipped":165,"errors":[]}}`
- `2026-12-16T13:13:47.0859858Z   tickers_processed=0`
- `2026-12-16T13:13:56.0573195Z {"ok":true,"action":"fetch_form4","stats":{"tickers_processed":5,"filings_found":40,"trades_inserted":0,"trades_skipped":89,"errors":[]}}`
- `2026-12-16T13:14:02.4454467Z {"ok":true,"action":"fetch_form4","stats":{"tickers_processed":5,"filings_found":26,"trades_inserted":1,"trades_skipped":66,"errors":[]}}`
- `2026-12-16T13:14:02.4480604Z Total tickers processed across batches: 0`
- `2026-12-16T13:14:02.4506334Z ##[error]SEC EDGAR Form 4 processed 0 tickers across all 3 batches. The handler likely returns ok=true with an empty ticker rotation. Ref #2318.`
- `2026-12-16T13:14:02.4513383Z ##[error]Process completed with exit code 1.`

**Root cause** — `main` @ `9dd88763f4`, `.github/workflows/sec-edgar-fetch.yml` line 40:

```
N=$(printf '%s' "$RESP" | jq -r 'if .ok then (.tickers_processed // 0) else 0 end' 2>/dev/null || echo 0)
```

The response is `{"ok":true,"action":"fetch_form4","stats":{"tickers_processed":5,...}}` — there is
no top-level `tickers_processed`, so the filter always returns 0.

**Fix shape:** read `(.stats.tickers_processed // .tickers_processed // 0)` so both response shapes
work.

**Scope:** this is the first scheduled run after the fail-loud fix. Run 49549166753
(2026-12-15T13:17:59Z) succeeded before the fix; earlier green runs (49295589777, 49076487498,
48790561204, 48554839187 — measured in #2318) reported 0 tickers silently. All weekday
`6 13 * * 1-5` scheduled runs will fail until the jq path is fixed.

**What I did NOT do:**
- Did not change the server-side `sec_edgar.php` handler (not at fault in this evidence).
- Did not re-verify the other fresh failures this tick: spike scanner 49803589741 13:06:13Z and
  ml-forward-test 49801898080 12:57:13Z — both previously documented defect classes.
- Did not review the open queue items that are stale in the prompt (#2082, #2080, #2079, #2078,
  #1824 are all closed on GitHub now) nor the 4 open issues (#2394–#2398, owner-gated).
