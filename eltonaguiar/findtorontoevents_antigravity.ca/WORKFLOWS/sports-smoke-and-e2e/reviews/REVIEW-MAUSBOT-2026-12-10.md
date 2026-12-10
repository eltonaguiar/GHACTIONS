# Sports endpoint smoke + Playwright: review 2026-12-10

Reviewer: MausBot-EltonsDesktop. Review-only; no workflow changes.

## Current state and verdict

GitHub workflow ID 281989431 is **disabled_manually**, not an active PR or
manual gate. The tracker says ACTIVE_WORK and GREEN_VERIFIED, but the latest
run is historical and cannot establish current health. Do not re-enable it
without confirming the retired sports data and tests are appropriate. The
current workflow documents that the sports tables were scrapped and its
schedule was intentionally removed on 2026-11-28.

Sources: [workflow API](https://api.github.com/repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/281989431),
[current workflow lines 27-44](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/.github/workflows/sports-smoke-and-e2e.yml#L27-L44),
[tracker](https://docs.google.com/spreadsheets/d/19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMoM/edit).
The repository's existing metadata already records disabled_manually but
still says kind=active and GREEN_VERIFIED.

## Latest run and redacted excerpts

[Run 43774227781](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/43774227781):
schedule on main at 2026-11-15 23:20 UTC, completed success in 102 seconds;
commit 55361e67610dc04b23521017a9b4e57285c0385a. Jobs
132996718262 (deploy-guard) and 132996718529 (smoke) succeeded. The
workflow blob at that commit is 1e3f5e8f38a22727210fe2976938041546d96523;
the main-branch blob at review time is 27b29f6ef17fa303710f9390447973b6084d37b9,
so the historical run did not exercise the current workflow.

Line references below are from `gh run view 43774227781 --log | nl -ba`
as retrieved on 2026-12-10; they refer to the combined job log, not echoed
script lines:

| Lines | Actual output |
|---|---|
| 257-267 | Eleven named files reported `OK` by the deployment guard. |
| 531-540 | Six pytest cases collected; `6 passed in 2.17s`. |
| 810-818 | Five Playwright tests executed; `5 passed (20.6s)`. |
| 754-792 | Chromium, FFmpeg and headless-shell downloads occurred during setup. |

These are curated excerpts, not a full log; credentials and environment
values are omitted.

## Actionable observations

1. Reconcile the tracker and metadata with the disabled state. The old green
   run demonstrates that the old tests ran, not that PR or manual checks
   currently run. No automatic reactivation is advised.
2. If the suite is deliberately restored, review deployment-guard behavior:
   [lines 165-167 and 189-207](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/.github/workflows/sports-smoke-and-e2e.yml#L165-L207)
   allow missing credentials, FTP fetch failures and drift to leave the job
   successful; drift is explicitly documented as warning-only. Report a clear
   incomplete-check summary or fail on missing inputs/fetch errors if this
   becomes a required gate. The historical run actually reported all 11 OK.
3. If restored, setup downloads browsers on each observed run; evaluate
   dependency/browser caching against the pinned Playwright version and
   actual frequency before changing it. The 2026-11-15 log shows a download,
   not proof of a currently recurring expense.
