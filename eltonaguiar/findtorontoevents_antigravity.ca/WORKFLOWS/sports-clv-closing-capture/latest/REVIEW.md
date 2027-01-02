# sports-clv-closing-capture - GREEN_VERIFIED
**Review:** 2027-01-02 (badge-only backlog batch 154)
**Verdict:** GREEN_VERIFIED - run 53276710746 success: capture found 0 events in the 15-min window (next event 18:10 UTC) and wrote 0 rows; freshness gate read 22 Pinnacle rows in 25h, verdict fresh
**Evidence:** reviews/2027-01-02-tick-run-53276710746-batch-154-sports-clv-closing-capture.md
**Next run must show:** the freshness gate keeps printing `"verdict": "fresh"` with rows >= 1, and a capture with events_in_window > 0 writes rows instead of only the empty report.
