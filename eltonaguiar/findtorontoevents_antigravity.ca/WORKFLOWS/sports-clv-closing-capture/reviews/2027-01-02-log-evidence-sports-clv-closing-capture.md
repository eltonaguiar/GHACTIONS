# sports-clv-closing-capture - GREEN_VERIFIED (log evidence)
**Run:** 53256047226 (schedule success, attempt 1, run number 2267, head `ec080f9da0`, created 2027-01-02 00:46:45 EST) - resolved from this workflow's own runs endpoint.
**Review:** 2027-01-02. The corpus row claimed `GREEN_VERIFIED` with a run id in `verdict_note` but no log evidence pointer - badge-only. This review replaces that with an actual log read.
**Verdict:** GREEN_VERIFIED
**Note:** the corpus `last_completed_run.id` (52665972829, batch 136, 2026-12-30) is stale relative to the newest run; the verdict below is from the newest run.

**Evidence (verbatim timestamped runtime log lines):**
- `2027-01-02T05:47:37.1052626Z 71 passed in 1.24s`
- `2027-01-02T05:47:39.9775644Z Artifact sports-clv-capture has been successfully uploaded! Final size is 507 bytes. Artifact ID is 18448806796`
- `2027-01-02T05:48:46.7941346Z   "rows": 22,`
- `2027-01-02T05:48:46.7943784Z   "verdict": "fresh",`
- `2027-01-02T05:48:46.7944245Z   "message": "22 row(s) in the last 25h (>= 1 required)"`

Zero line-start `##[error]` / `##[warning]` in the whole log.

**Caveat (not a failure, but not green either):** the "Upload preserved closing lines (DB unreachable)" step had nothing to upload:
- `2027-01-02T05:47:40.1446748Z No files were found with the provided path: reports/sports_clv_preserved_last.json. No artifacts will be uploaded.`

So the preserved-last fallback artifact is still absent (same caveat as batch 136). The freshness gate passed on live rows (newest 2027-01-02 02:39:31), so the pipeline is not stale - but if the DB becomes unreachable the preserved lines would not be there to fall back on.

**Next run must show:** 71 passed, rows >= 1 with verdict fresh, and (to clear the caveat) a non-empty `reports/sports_clv_preserved_last.json` upload when the DB is unreachable.
