# The 38 HIGH flags, resolved to 14 — by checking commit dates, the step I kept skipping — 2026-12-09 (wakeup 55)

## The method that was missing
Five cycles ago I raised "38 HIGH-confidence silent failures published as GREEN_VERIFIED" and then spent two
cycles discovering that most were already fixed. The check I kept skipping is one API call per workflow:

```
GET /repos/{o}/{r}/commits?path=.github/workflows/<file>&per_page=1     → committer date
compare to the review's date (the reviews are REVIEW-*-2026-12-09, generated on 2026-12-09)
```

If the workflow file changed **on or after** the review date, the review describes a state that no longer
exists and its flag cannot be acted on as written.

## Result over all 38
| | count |
|---|---|
| workflow changed on/after the review date → **presumptively stale** | **24** |
| workflow untouched since before the review → **still live candidate** | **14** |
| unknown | 0 |

## The 14 that remain
| workflow | last change | what changed |
|---|---|---|
| ab_analysis | 2026-12-08T21:44 | v7 pin bump |
| academic-strategies-daily | 2026-12-08T21:44 | v7 pin bump |
| ai-model-portfolios-daily | 2026-12-08T21:44 | v7 pin bump |
| **audit-dashboard** | 2026-12-08T22:46 | workflow-level PYTHONPATH |
| bond-agent | 2026-12-08T21:44 | v7 pin bump |
| deploy-competition-to-site | 2026-12-08T21:24 | checkout v7 pin bump |
| forward-ledger-sync | 2026-12-08T21:44 | v7 pin bump |
| master-automation-scheduler | 2026-12-08T22:41 | cron de-conflict |
| ml-feedback-retrain | 2026-12-08T21:44 | v7 pin bump |
| **ops-ftp-locate** | 2026-11-26 | ops probe (never re-run) |
| paper-pilot-daily | 2026-12-08T21:44 | v7 pin bump |
| pick-monitor-30min | 2026-12-08T23:00 | merge of an unrelated fix |
| prediction-quality-tracker | 2026-12-08T21:44 | v7 pin bump |
| **runner-smoke-test-linux** | 2026-11-26 | sudo bound |

**"Untouched" is not the same as "unfixed".** Eight of the fourteen were last changed by a mechanical
`actions/*` v7 pin bump, which cannot have addressed a `module_not_found`, so for those the flag is still
open by construction. `audit-dashboard`'s 22:46 change added workflow-level PYTHONPATH, which *might* address
a module complaint — that needs its own check, not an inference. `ops-ftp-locate` and
`runner-smoke-test-linux` have not been touched since 2026-11-26 and have barely run since.

## What this makes actionable
A worklist of **14** instead of 38, with the two mechanical-bump cohorts separable from the one real
candidate, and the four with no recent change at all (`ops-ftp-locate`, `runner-smoke-test-linux`) arguably
residue rather than live defects. That is small enough to review one by one.

## Cost of not having done this first
Two cycles of re-reporting, one retracted "38", and three peer-fixed items reported as open. The check is
~1 second per workflow and I had the API budget the whole time.
