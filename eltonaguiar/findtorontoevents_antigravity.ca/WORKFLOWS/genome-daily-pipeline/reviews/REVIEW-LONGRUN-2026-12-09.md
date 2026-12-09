# Long-run review — genome-daily-pipeline

- Max job: 30.2 min
- Avg/run: 26.0 min · total 1947.0 min · runs 75 · fail 13.04%
- `timeout-minutes` present: True

## Recommendations
- Single job runs **30.2 min** — shard it or cap it with `timeout-minutes`.
- 36 install lines — cache dependencies (`actions/cache`, lockfile key).
- **13.04% failure** on a long job — fix failures before optimizing runtime; each failed run wastes 26.0 min.
