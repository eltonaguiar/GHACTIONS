# /audit is 3h45m stale right now — schedule delay + job duration, measured end to end

Measured 2026-12-09T20:47Z by fetching the payload the page actually renders (not the badge, not the run list).

## What the page serves

| file | bytes | `generated_at` | age at 20:47Z |
|---|---|---|---|
| `/audit/data/dashboard_data.json` | **29,003,868** | 2026-12-09T17:02:37Z | **224.6 min** |
| `/audit/data/money_ready_verdict.json` | 51,136 | 2026-12-09T17:01:25Z | 225.8 min |

## Why, in the producer's own terms

1. The last **completed** `audit-dashboard` run is `48347967262` at **16:21:25Z** — it produced the 17:02 payload.
2. The **18:10** scheduled slot did not start until **20:18:53Z** — a **128-minute** delay.
3. That run was still executing at 20:47Z (~29 min in, 12 of 62 steps, no failures), inside its documented
   63–125 min envelope.

So the age is `128 min of schedule delay + however long the job takes`. At 17:02 + 3h45m the page is showing data
from before the current run even started.

## What this is not

Not a producer outage. The workflow delivers (14 of 15 slots earlier today), the job is progressing through its
steps, and the deploy path is unchanged. This is latency: a 3-hourly cron whose runs can be delayed past the next
slot and then take an hour.

## What the page should say, and does

The page has a "Last updated" element populated from `generated_at`, so a reader *can* see the age — which is the
right design. The defect would be a page that shows the freshness as current when the payload is 3h45m old.

## Second observation: payload size

**29 MB** for `dashboard_data.json`, against **13 MB** at the other published path. Every producer run rewrites and
re-deploys it three times an hour if the schedule keeps up. That is the largest single artefact in this repo's
pipeline and the reason a 63–125 min job is plausible.

## Rule

Judge a dashboard by the `generated_at` of the file it renders, at a stated clock time. A run list, a green badge and
a "producer succeeded" line are all compatible with a page showing data from three hours ago.
