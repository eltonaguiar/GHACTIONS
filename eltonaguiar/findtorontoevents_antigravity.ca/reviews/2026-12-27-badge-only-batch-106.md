# Badge-only batch 106: last 3 rows re-verified against real runs (2026-12-27)

After batch 105 the badge-only backlog (active, scheduled, `GREEN_VERIFIED`/`PROVISIONAL_GREEN`, no
`last_verified_run_id`) held exactly three rows. Each was re-checked by resolving the newest run from
**that workflow's own runs endpoint** (no status filter) and reading a verbatim timestamped runtime line
from the run's log archive. Nothing here comes from a badge.

| slug | run id | event | conclusion | verbatim runtime line | verdict |
|---|---|---|---|---|---|
| refresh-top-movies | 52034278478 | schedule | success | `Total: 60 movies, 58 with trailers` + `Wrote .../top-movies.json (39,376 bytes)` + `[main 576ca138] Auto-refresh top movies data` | GREEN_VERIFIED |
| smart-money-tracker | 51777123378 | schedule | success | `Scores calculated: 12` but every top score `0/100`, `Challenger rank: 1/0/?`, `Challenger win rate: 0%` | PROVISIONAL_GREEN |
| value_screener_weekly | 50745298972 | schedule | success | `Wrote 22 picks to alpha_engine/data/value_screener_picks.json` + `n_emitted=22` | GREEN_VERIFIED |

Notes:

- `refresh-top-movies` committed 576ca138 and wrote 39,376 bytes of data; the run's only warning is that
  `deploy-movieshows-all.yml` is `disabled_manually`, so no downstream deploy fired. That is a separate
  workflow's state, not a failure of this one.
- `smart-money-tracker` is the reason this batch is not 3/3 promotions: the consensus step printed 12
  "calculated" scores that are all `0/100`, and the showdown step printed a rank of `1/0/?` (rank 1 out
  of 0 algorithms) with a 0% win rate while exiting 0. A green run with an empty payload is not evidence
  of a working side effect, so its meta was demoted to PROVISIONAL_GREEN (it had said GREEN_VERIFIED
  while its own latest/REVIEW.md said PROVISIONAL_GREEN).
- `value_screener_weekly`: the newest run overall is a 2026-12-24 push run (51675986152) with zero jobs -
  a startup failure of the pushed tree at sha eea0ecd2 that hit many workflows - not a step failure. The
  newest completed scheduled run is the cited one.
- Every run was also checked without the status filter, so a newer failure could not hide behind an older
  success; for smart-money-tracker and value_screener_weekly the newer zero-job push failures are
  recorded above rather than omitted.
