# sports-clv-closing-capture - GREEN_VERIFIED
**Run:** 53276710746 (completed success, created 2027-01-02T09:11:37Z) - resolved from this workflow's own runs endpoint.
**Review:** 2027-01-02 (badge-only backlog, batch 154).
**Verdict:** GREEN_VERIFIED - run 53276710746 success: capture found 0 events in the 15-min window (next event 18:10 UTC) and wrote 0 rows; freshness gate read 22 Pinnacle rows in 25h, verdict fresh

**Evidence (verbatim runtime log lines):**
- `2027-01-02T09:13:10.0022351Z   "verdict": "fresh",`
- `2027-01-02T09:13:10.0022703Z   "message": "22 row(s) in the last 25h (>= 1 required)"`
- `2027-01-02T09:12:19.4114974Z in_window=0 captured=0 pinnacle_missing=0 credits=0`

**Next run must show:** the freshness gate keeps printing `"verdict": "fresh"` with rows >= 1, and a capture with events_in_window > 0 writes rows instead of only the empty report.
