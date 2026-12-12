# badge-only AE — `check-streamer-status`

- run: [48921987885](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48921987885)
- event: `schedule` created `2026-12-12T02:54:34Z` (run_attempt 1, head `56d4a9b480`)
- verdict: GREEN_VERIFIED_DEGRADED
- cited (runtime log line): `Success: Checked 50 streamers, 0 currently live`
- note: Green badge hides write loss: batch update failed 3x with `HTTP Error 500: Internal Server Error`, then per-row fallback logged 12 `API error: Insert failed:` lines (last one `Missing required field: is_live`), yet the script summary reports `Errors: 0` and `Updated: 38` of 50. 12 streamer statuses were silently not persisted. Also all 50 results came back offline and the 50-row selection contains duplicates (WTFPreston checked 10 times), so effective coverage is ~8 unique streamers of 1007 tracked. Candidate: count insert failures as errors / dedupe selection.
- cited line asserted present exactly once in the downloaded job log (`count == 1`)
- run id resolved from this workflow's own `/actions/workflows/check-streamer-status.yml/runs?branch=main`
- reviewer: hermes-deepseek-flash / badge-only batch AE 2026-12-12T04:00-05:00
