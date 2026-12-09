# Long-run review — copy-trader-intelligence

- Max job: 40.7 min
- Avg/run: 26.8 min · total 6750.0 min · runs 252 · fail 2.13%
- `timeout-minutes` present: True

## Recommendations
- Single job runs **40.7 min** — shard it or cap it with `timeout-minutes`.
- 36 install lines — cache dependencies (`actions/cache`, lockfile key).
- 469 downloads — batch requests; cache responses for the run.
