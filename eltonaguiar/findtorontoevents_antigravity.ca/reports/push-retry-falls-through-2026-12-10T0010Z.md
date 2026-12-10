# 42 workflows drop their output quietly if a push fails three times

**Measured 2026-12-10T00:10Z** on `findtorontoevents_antigravity.ca@main`.

## The shape

```bash
for i in 1 2 3; do
  bash .github/scripts/safe_push.sh && break
  echo "Push attempt $i failed, retrying..."
  sleep 5
done
```

The loop retries, and when all three attempts fail it **falls through with exit 0**. The run's commits stay local to the
runner and are discarded when the job ends, while the job reports success. For a workflow whose entire product is a
committed JSON file, that is the whole output.

**216 workflows call `safe_push.sh`; 42 use this retry loop with no failure exit** (pattern match across
`.github/workflows/`, not individually read — the count is a floor for the shape, not a proof of 42 live defects).

## The instance I read end to end

`polymarket-signals` (48 runs/day, four picks files):

```
Commit results  error: failed to push some refs to 'https://github.com/eltonaguiar/findtorontoevents_antigravity.ca'
                [main 01dcdb0d] Prediction market signals 2026-12-09 23:43 UTC [skip ci]
Commit results  475633af53d   (landed 23:44:22Z)
```

First push failed at **23:44:10**, the retry recovered at **23:44:22**, and both picks files are on main. **The retry is
doing real work** - which is exactly why its exhaustion must be loud rather than a quiet green. PR **#1854** makes that
one step fail the job on triple failure.

## Frequency, measured the same hour

| | |
|---|---|
| workflows with a cron | **362** |
| expected runs/day from their cron expressions | **4,096** |
| busiest | `meme-scanner-v2` **176/day** (144 from `6-59/10 * * * *`) |
| next | `crypto-winner-scan` 101, `sports-data-snapshots` 96, `realtime-challenge` 96, `ml-battleground-c` 96 |
| then | `signal-engine` 49, then a block of 48s: `winner-pattern-scanner`, `sustained-gainer-scan`, `regime-terminal`, `quan-engine-live`, `polymarket-signals` |

An earlier measurement in this corpus said 346 workflows / 3,619 runs/day; the population grew. Quote the timestamp.

## Correction: the polymarket endpoint is not dead

`reports/endpoint-health-2026-12-09.md` recorded *"polymarket data-api is 410 wholesale"*. The 23:43Z run fetched **207
Polymarket crypto markets** (events + markets endpoints), kept **29 of 500** under the strict filter, generated 28
probability signals and 4 picks; the Kalshi path produced 10; whale intelligence produced 11. Whatever endpoint returned
410 is not the one this workflow depends on, and the blanket claim would have justified switching off a working
workflow. The correction belongs beside the original claim rather than in a new file.
