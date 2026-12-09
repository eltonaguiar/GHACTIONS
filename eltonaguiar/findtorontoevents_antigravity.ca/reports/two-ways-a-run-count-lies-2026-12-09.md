# Two ways a run-count lies — measured 2026-12-09 (wakeup 163)

Any agent judging "is the queue backed up?" from the Actions API will get two wrong answers here.

## 1. `total_count` ignores the `status` filter

| query | `total_count` | runs actually returned |
|---|---|---|
| `/actions/runs?status=in_progress&per_page=1` | **67** | — |
| `/actions/runs?status=in_progress&per_page=100` | — | **17** |

Reading `total_count` reports 67 runs in flight. Listing them reports 17. The filtered list is the
truth; `total_count` on this endpoint is not filtered. Never quote it as a backlog size.

## 2. "queued" is not always a queue

Four runs have reported `status: queued` since **2026-12-07T19:12–19:22Z** (~44 h):

| run | workflow | created |
|---|---|---|
| 47899532422 | CI | 2026-12-07T19:12:20Z |
| 47899532172 | Verification Tests | 2026-12-07T19:12:20Z |
| 47899650191 | Swarm State Sync | 2026-12-07T19:13:26Z |
| 47900249436 | Multi-Asset Copytrader Scanner v2 | 2026-12-07T19:22:24Z |

They are **orphans, not a backlog**:

* `GET /actions/runs/{id}/jobs` returns **zero jobs** for all four — nothing is waiting on a runner.
* `POST /actions/runs/{id}/cancel` returns **409 "Cannot cancel a workflow run that has not been queued
  yet"** — GitHub does not consider them queued, even though it reports `status: queued`.
* The same four workflows have run normally hundreds of times since: `ci.yml` 48332691137 (15:09Z,
  success), `verification-tests.yml` 48332792401 (15:09Z, success), `swarm-sync-v2.yml` 48334163634
  (15:16Z, success), `multi-asset-scanner.yml` 48328088679 (14:47Z, success).

So a monitor that counts `status=queued` shows a permanent backlog of 4 that will never clear and that
no workflow is waiting behind. Treat a queued run as real only when it has jobs attached and its age is
plausible for its workflow; otherwise it is an orphan from a 2026-12-07 event and must be excluded.
