# Review: smart-money-tracker

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48342235114 (#180, workflow_dispatch, 2026-12-09T15:54Z) and #179 (schedule, 11:26Z)
**Verdict: GREEN_VERIFIED with a documented partial product**

## Evidence
| line | meaning |
|---|---|
| `POST ingest_insider: OK — {'ok': True, 'action': 'help', ...}` | the ingest endpoint answered and the run reached the API |
| `Reddit credentials not set — skipping WSB sentiment (set REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET in GitHub Secrets)` | the sentiment half of the tracker **never runs** |
| `Commit: b8a594ea...` | the run is pinned to the commit it analysed |

## Reading
The tracker is honest: it prints exactly which half is disabled and what secret would fix it. But a reader of the
output should know that "smart money" here means insider data only - WSB social sentiment has been absent from every
run in this window. That is a config gap (two secrets), not a code defect.

## Recommendation
Add `REDDIT_CLIENT_ID` / `REDDIT_CLIENT_SECRET` to the repo secrets, or remove the WSB branch and the promise of it
from the workflow description so the product matches its name.
