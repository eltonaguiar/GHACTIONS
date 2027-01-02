# zero-job-run-guard - GREEN_VERIFIED (log evidence)
**Run:** 53254004818 (schedule success, attempt 1, run number 557, head `80729f28f5`, created 2027-01-02 00:25:55 EST) - resolved from this workflow's own runs endpoint.
**Review:** 2027-01-02. The corpus row claimed `GREEN_VERIFIED` with a run id only in `verdict_note` and no log evidence pointer - badge-only. This review replaces that with an actual log read.
**Verdict:** GREEN_VERIFIED
**Note:** the corpus `last_completed_run.id` (52056747571, 2026-12-27) and `verdict_note` run id (52923419884) both lag the newest run; the verdict below is from the newest run.

**Evidence (verbatim timestamped runtime log lines):**
- `2027-01-02T05:26:35.1360002Z self-test OK: zero-job failure flagged, ordinary failure not, cap honoured`
- `2027-01-02T05:26:39.8565685Z scanned 299 runs; looked up jobs for 0 failures; zero-job runs: 0`
- `2027-01-02T05:26:40.6432475Z Artifact zero-job-runs has been successfully uploaded! Final size is 203 bytes. Artifact ID is 18447668179`

Zero line-start `##[error]` / `##[warning]` in the whole log. The self-test proves the detector still flags a zero-job failure and does not flag an ordinary one, so `zero-job runs: 0` is a real measurement, not a blind pass. The scan window happened to contain 0 failures (hence 0 job lookups, vs 40 in the earlier note) - that is window luck, not a weaker check.

**Next run must show:** `self-test OK` and a `scanned N runs; ... zero-job runs: 0` line with the artifact uploaded.
