# deals-refresh — SILENT_FAILURE
**Review:** 2026-12-19 (re-evidence run 49312769956)
**Verdict:** SILENT_FAILURE — newest main run 49312769956 (schedule, success, 2026-12-14T14:45:13Z) printed `Last updated: 2026-02-10T22:00:00-05:00` and `WARNING: 5 deal(s) may have expired!` at runtime yet exited 0; no git add/upload-artifact on live main, so nothing persists and the badge stays green.
**Evidence:** `reviews/2026-12-19-run-49312769956-recheck.md` (verbatim runtime lines, log zip 5,341 B, ##[error] 0).
**Next run must show:** fresh `Last updated:` + `All active deals are current.`, or the expired branch exits 1.
