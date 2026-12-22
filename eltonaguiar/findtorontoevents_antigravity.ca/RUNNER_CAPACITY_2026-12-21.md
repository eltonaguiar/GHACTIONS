# gx10 runner capacity vs queue (measured 2026-12-21 ~23:5xZ)

- gx10 (192.168.2.52): 20 cores, load average 4-5, 121 GB RAM (48 GB used), disk 81%, **3 runner listeners** (gx10-arm64-linux, -2 = runner-b, -3).
- At the time of measurement, 10 runs were in progress: **3 on gx10** (one long job each occupies a runner) and 7 on ubuntu-latest.
- gx10-labelled runs waiting in the queue: Protected Path Guard since 18:00Z (**~6 h**), Cross-System Signal Aggregator since 18:33Z (~5.5 h), Deploy Battleground to FTP since 23:06Z, Deploy Competition to Live Site since 23:56Z.
- 50 workflows had a latest run that never concluded; the oldest queued was 5.3 h old.
- 4 runs from 2026-12-07 are stuck in `queued` with no jobs and no labels - GitHub-side orphans, not cancellable (409), not a capacity problem.

## Conclusion
The box is NOT saturated (20 cores, load 4-5, 3 jobs running), but the runner POOL is: 3 slots for ~39 active gx10 workflows, several of them long jobs. The 5-6 h waits come from the slot count, not CPU or memory.

## Options, cheapest first
1. Add runner instances on gx10 (it has CPU headroom: load ~4 on 20 cores). Register 2-3 more runner dirs, e.g. one more service, and the queue drains without moving any workflow.
2. Move gx10-only-for-WAF jobs back to hosted runners where the target host does not bot-challenge (most trading/data jobs are fine on ubuntu-latest); keep gx10 for torontoevent.net / findtorontoevents.ca callers.
3. Shorten long jobs (the three currently in progress) or split them.

## Update 2026-12-22 ~03:15Z (omp)
- Runner unit names changed: the pool is `gx10-runner-3`, `gx10-runner-b`, `gx10-runner-c` (all active). The old `runner-b.service`/`runner-c.service` are disabled-20261210 files - querying those names reads 'inactive' and is misleading.
- `gx10-runner-4..10` are all inactive (no flapping).
- While the runners were idle, all three workspaces were reset to main and cleaned: 0 dirty files, sparse unset, 0 skip-worktree flags.
- Disk on / is 82% used - worth watching before adding more runners, since each workspace is a full checkout.

## Update 2026-12-22 02:48Z: a 4th runner added
- Registered `gx10-arm64-linux-4` (dir `~/gx10-runner-4`, unit `gx10-runner-4.service`, labels self-hosted,Linux,ARM64,gx10) with a fresh registration token passed over stdin.
- Verified via the API: 4 runners online. Journal: 'Connected to GitHub' / 'Listening for Jobs'.
- Disk: ~5.8G more per runner; / was 82% before (162G free), so still room for a few, not many.

## Update 2026-12-22 02:55Z: stale runner units purged
- Removed orphan units gx10-runner-5..10.service (no directories existed) and the disabled-20261210 files runner-b/c.service.disabled.
- Kept the four active runners: gx10-runner-3, gx10-runner-4 (new), gx10-runner-b, gx10-runner-c. GitHub shows exactly 4 registered runners, no stale offline ones.
