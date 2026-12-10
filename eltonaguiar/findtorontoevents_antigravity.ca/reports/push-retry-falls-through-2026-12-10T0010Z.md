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

## Scope, measured properly: 51 workflows, four shapes

The first pass counted by grepping for the literal `for i in 1 2 3` text and found 42. Parsing the loop body instead
(block regex, per file, from `origin/main`) finds **51** workflows that retry `safe_push.sh` and never fail the step when
every attempt fails, in four distinct shapes:

| shape | count | what the loop does |
|---|---|---|
| `simple-break` | 37 | `safe push && break` / echo / `sleep 5` |
| `rebase-retry` | 10 | aborts a rebase between attempts |
| `backoff` | 3 | `sleep $((i*10))` or `${i}0` |
| `stash-retry` | 1 | `git stash --include-untracked` before pushing |

**28 are patched here**: the 37 simple-break files minus 9 that had drifted from the uniform body, plus the one
verified instance. PR **#1854** fixes `polymarket-signals` (the log I read end to end); PR **#1855** fixes the other 27 in
one mechanical transform - `pushed=0`, `if bash safe_push.sh; then pushed=1; break; fi`, then a post-loop
`::error::push failed after 3 attempts` with `exit 1`. Every file was parsed with `yaml.safe_load` after the edit.

**23 are deliberately left alone.** A rewrite around a `rebase` or a `stash` can turn a green workflow red on every run,
which is worse than the silent drop it would fix. Those need a per-shape reading.

## The honest limit of this claim

The shape is proven on one workflow (the 23:43Z push that failed and recovered). For the other 50 it is a **pattern
match**, not a verified defect: a workflow whose remote rarely moves may never hit three consecutive failures, and one
that always commits `[skip ci]` pushes easily. What is certain is that when it does happen, the output is lost and the
badge stays green - which is the class the corpus exists to make visible.
