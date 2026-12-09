# Long-run review — audit-dashboard

- Max job: 110.2 min
- Avg/run: 74.3 min · total 5649.0 min · runs 76 · fail 27.27%
- `timeout-minutes` present: True

## Recommendations
- Single job runs **110.2 min** — shard it or cap it with `timeout-minutes`.
- 532 timeout-shaped lines — network waits dominate; add caching/batching and a per-step timeout.
- 139 install lines — cache dependencies (`actions/cache`, lockfile key).
- 6 sleep lines — replace fixed sleeps with a readiness poll.
- **27.27% failure** on a long job — fix failures before optimizing runtime; each failed run wastes 74.3 min.
