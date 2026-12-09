# Long-run review — top 12 — 2026-12-09

## Two design notes before the list

**`discord-bot` is long by design, not by defect.** The YAML runs `cron: 7 */6 * * *`
with `timeout-minutes: 355` and `timeout 20400 python discord_bot.py` (5 h 40 m). It is a
long-poll bot that deliberately occupies a hosted runner for almost the whole 6-hour window.
That is ~95% of one runner, 11,338 min total. The fix is placement, not code: move it to a
self-hosted runner, or shorten each shift and let the next cron pick up. Do **not** simply
lower the timeout — `cancel-in-progress: false` exists because the next cron was killing it.

**`audit-dashboard` has the right timeout and the wrong failure rate.** `timeout-minutes: 115`
matches the measured 63–125 min. Its 27.27% failure rate is the real cost: 76 runs × 74.3 min
average with 532 timeout-shaped log lines and 139 install lines. Fix failures first, then cache
dependencies; sharding is secondary.


Measured from retained log timestamps. Recommendations are mechanical; each needs
a validation run after the change.

## `discord-bot`

- max job **342.0 min** · avg/run 343.6 · total 11338.0 min · runs 33 · fail 0.0%
- branch `main` · quadrant Q4 · `timeout-minutes` in YAML: **True**

- Single job runs **342.0 min** — shard it or cap it with `timeout-minutes`.

## `2hour_challenge`

- max job **122.5 min** · avg/run 122.2 · total 733.0 min · runs 6 · fail 0.0%
- branch `main` · quadrant Q4 · `timeout-minutes` in YAML: **True**

- Single job runs **122.5 min** — shard it or cap it with `timeout-minutes`.

## `audit-dashboard`

- max job **110.2 min** · avg/run 74.3 · total 5649.0 min · runs 76 · fail 27.27%
- branch `main` · quadrant Q3 · `timeout-minutes` in YAML: **True**

- Single job runs **110.2 min** — shard it or cap it with `timeout-minutes`.
- 532 timeout-shaped lines — network waits dominate; add caching/batching and a per-step timeout.
- 139 install lines — cache dependencies (`actions/cache`, lockfile key).
- 6 sleep lines — replace fixed sleeps with a readiness poll.
- **27.27% failure** on a long job — fix failures before optimizing runtime; each failed run wastes 74.3 min.

## `alpha-engine-live`

- max job **59.4 min** · avg/run 53.0 · total 5620.0 min · runs 106 · fail 0.0%
- branch `main` · quadrant Q2 · `timeout-minutes` in YAML: **True**

- Single job runs **59.4 min** — shard it or cap it with `timeout-minutes`.
- 162 timeout-shaped lines — network waits dominate; add caching/batching and a per-step timeout.
- 34 install lines — cache dependencies (`actions/cache`, lockfile key).
- 9 sleep lines — replace fixed sleeps with a readiness poll.
- 547 downloads — batch requests; cache responses for the run.

## `strategy-exploration`

- max job **51.8 min** · avg/run 37.6 · total 753.0 min · runs 20 · fail 0.0%
- branch `main` · quadrant Q4 · `timeout-minutes` in YAML: **True**

- Single job runs **51.8 min** — shard it or cap it with `timeout-minutes`.

## `dynamic-alpha-engine`

- max job **44.7 min** · avg/run 33.0 · total 3205.0 min · runs 97 · fail 0.0%
- branch `main` · quadrant Q4 · `timeout-minutes` in YAML: **True**

- Single job runs **44.7 min** — shard it or cap it with `timeout-minutes`.
- 190 timeout-shaped lines — network waits dominate; add caching/batching and a per-step timeout.
- 28 install lines — cache dependencies (`actions/cache`, lockfile key).
- 725 downloads — batch requests; cache responses for the run.

## `ml-monthly-retrain`

- max job **42.4 min** · avg/run 43.0 · total 43.0 min · runs 1 · fail 0.0%
- branch `main` · quadrant Q4 · `timeout-minutes` in YAML: **True**

- Single job runs **42.4 min** — shard it or cap it with `timeout-minutes`.

## `mirror-site`

- max job **41.5 min** · avg/run 30.0 · total 959.0 min · runs 32 · fail 0.0%
- branch `main` · quadrant Q4 · `timeout-minutes` in YAML: **True**

- Single job runs **41.5 min** — shard it or cap it with `timeout-minutes`.
- 2 sleep lines — replace fixed sleeps with a readiness poll.

## `copy-trader-intelligence`

- max job **40.7 min** · avg/run 26.8 · total 6750.0 min · runs 252 · fail 2.13%
- branch `main` · quadrant Q2 · `timeout-minutes` in YAML: **True**

- Single job runs **40.7 min** — shard it or cap it with `timeout-minutes`.
- 36 install lines — cache dependencies (`actions/cache`, lockfile key).
- 469 downloads — batch requests; cache responses for the run.

## `alpha-engine-fast`

- max job **37.1 min** · avg/run 29.6 · total 6103.0 min · runs 206 · fail 0.0%
- branch `main` · quadrant Q2 · `timeout-minutes` in YAML: **True**

- Single job runs **37.1 min** — shard it or cap it with `timeout-minutes`.
- 176 timeout-shaped lines — network waits dominate; add caching/batching and a per-step timeout.
- 83 install lines — cache dependencies (`actions/cache`, lockfile key).
- 288 downloads — batch requests; cache responses for the run.

## `genome-daily-pipeline`

- max job **30.2 min** · avg/run 26.0 · total 1947.0 min · runs 75 · fail 13.04%
- branch `main` · quadrant Q3 · `timeout-minutes` in YAML: **True**

- Single job runs **30.2 min** — shard it or cap it with `timeout-minutes`.
- 36 install lines — cache dependencies (`actions/cache`, lockfile key).
- **13.04% failure** on a long job — fix failures before optimizing runtime; each failed run wastes 26.0 min.

## `baby-strat-forward-paper`

- max job **26.3 min** · avg/run 20.1 · total 4009.0 min · runs 199 · fail 0.0%
- branch `main` · quadrant Q2 · `timeout-minutes` in YAML: **True**

- 76 install lines — cache dependencies (`actions/cache`, lockfile key).
- 2451 downloads — batch requests; cache responses for the run.

