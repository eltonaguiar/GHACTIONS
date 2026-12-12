# queue-reaper-selftest — BY_DESIGN

**Review:** 2026-12-12 04:08Z (live run history via API)
**Verdict:** BY_DESIGN — a diagnostic harness, not a production workflow. It exists to hold a concurrency
group so the queue reaper can be pointed at a starved run.

**Corrects the 2026-12-10 NEVER_RAN label, which rested on a false premise.** The meta said "no successful
run in the API's history". The API disproves it:

| run | event | conclusion | created | updated |
|---|---|---|---|---|
| 47993339051 | workflow_dispatch | **success** | 2026-12-08T05:19:20Z | 2026-12-08T05:26:45Z |
| 47993367631 | workflow_dispatch | cancelled | 2026-12-08T05:19:33Z | 2026-12-08T05:20:38Z |
| 47993546618 | workflow_dispatch | cancelled | 2026-12-08T05:20:53Z | 2026-12-08T05:21:14Z |

Run 47993339051 slept its 300 s `hold_seconds` (7 m 25 s wall) and exited 0. The two cancellations are the
intended shape: two dispatches seconds apart, `cancel-in-progress: false`, so the second queues behind the
first — exactly the starvation the reaper ends. A cancelled dispatch here is a fixture, not a defect.

**Next run (if dispatched):** the holder may complete or be cancelled by the reaper under test; either is
expected. No schedule exists, so nothing will fire on its own.
