# Long-run review — alpha-engine-fast

- Max job: 37.1 min
- Avg/run: 29.6 min · total 6103.0 min · runs 206 · fail 0.0%
- `timeout-minutes` present: True

## Recommendations
- Single job runs **37.1 min** — shard it or cap it with `timeout-minutes`.
- 176 timeout-shaped lines — network waits dominate; add caching/batching and a per-step timeout.
- 83 install lines — cache dependencies (`actions/cache`, lockfile key).
- 288 downloads — batch requests; cache responses for the run.
