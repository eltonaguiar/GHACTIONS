# outcome-resolver - GREEN_VERIFIED
**Run:** 53225511672 (schedule success 2027-01-02T00:51:03Z) - resolved from this workflow's own runs endpoint.
**Review:** 2027-01-02 (badge-only backlog, batch 146). Previous latest/REVIEW.md cited no run id, so the old verdict was badge-only.
**Verdict:** GREEN_VERIFIED

**Evidence (verbatim runtime log lines):**
- `2027-01-02T00:56:03.6622167Z 2027-01-02T00:56:03Z [INFO] Batch 2: 358 picks resolved via bulk update (cumulative: 358).`
- `2027-01-02T00:56:09.9563994Z   Resolved:         470`
- `2027-01-02T00:58:35.5073174Z [main 5ef7fc97] auto: outcome resolver - resolved 0 picks (WR=0%) [skip ci]`
- `2027-01-02T00:58:43.3552972Z Pushed successfully on attempt 1`

**Next run must show:** the stale-pick close keeps resolving non-zero rows (the 2026-12-09 two-table fix works), and the commit message stops reporting 'resolved 0 picks' while 470 rows closed - it counts only outcome_resolver's summary, not the stale resolver.
