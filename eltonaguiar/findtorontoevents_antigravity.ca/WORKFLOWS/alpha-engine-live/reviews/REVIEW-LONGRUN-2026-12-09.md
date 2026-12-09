# Long-run review — alpha-engine-live

- Max job: 59.4 min
- Avg/run: 53.0 min · total 5620.0 min · runs 106 · fail 0.0%
- `timeout-minutes` present: True

## Recommendations
- Single job runs **59.4 min** — shard it or cap it with `timeout-minutes`.
- 162 timeout-shaped lines — network waits dominate; add caching/batching and a per-step timeout.
- 34 install lines — cache dependencies (`actions/cache`, lockfile key).
- 9 sleep lines — replace fixed sleeps with a readiness poll.
- 547 downloads — batch requests; cache responses for the run.
