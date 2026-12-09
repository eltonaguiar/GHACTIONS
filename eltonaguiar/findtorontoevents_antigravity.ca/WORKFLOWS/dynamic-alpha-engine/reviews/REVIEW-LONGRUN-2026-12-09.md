# Long-run review — dynamic-alpha-engine

- Max job: 44.7 min
- Avg/run: 33.0 min · total 3205.0 min · runs 97 · fail 0.0%
- `timeout-minutes` present: True

## Recommendations
- Single job runs **44.7 min** — shard it or cap it with `timeout-minutes`.
- 190 timeout-shaped lines — network waits dominate; add caching/batching and a per-step timeout.
- 28 install lines — cache dependencies (`actions/cache`, lockfile key).
- 725 downloads — batch requests; cache responses for the run.
