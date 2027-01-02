# regime-terminal - GREEN_VERIFIED
**Run:** 53279458428 (schedule success, head main, created 2027-01-02T09:37:54Z) - resolved from this workflow's own runs endpoint (regime-terminal.yml).
**Review:** 2027-01-02 (badge-only backlog, batch 155).
**Verdict:** GREEN_VERIFIED - run 53279458428 success: 42 markets scanned, the regime bridge wrote both state files, and the state push landed

**Evidence (verbatim runtime log lines):**
- `2027-01-02T09:40:14.0821088Z   Markets scanned:  42`
- `2027-01-02T09:40:14.3098545Z   Bridge complete.`
- `2027-01-02T09:40:24.6185257Z Pushed successfully on attempt 1`

**Next run must show:** the next scan prints its market count and 'Bridge complete.', then a successful push of regime state.
