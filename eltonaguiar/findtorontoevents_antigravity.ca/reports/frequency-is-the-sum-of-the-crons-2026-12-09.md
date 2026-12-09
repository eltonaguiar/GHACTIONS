# Frequency is the sum of the crons — and the corpus's table was wrong by up to 22× — 2026-12-09 (wakeup 123)

The corpus names the highest-frequency workflows as `tv-paper-tpsl-watchdog` and `crypto-winner-scan` at **96/day**,
and `gainer-predictor` at **48/day**. I checked all three against main and against their own run history.

## What the crons actually say

| workflow | corpus claim | cron on main | cron → runs/day | measured (API) |
|---|---|---|---|---|
| `tv-paper-tpsl-watchdog` | 96/day | `11,41 * * * *` | **48** | 87 in the last 24 h |
| `crypto-winner-scan` | 96/day | `2 */6 * * *` (+ weekly) | **4** | **4.3/day** over 563 h |
| `gainer-predictor` | 48/day | `3 * * * *` | **24** | 45.6/day over 52 h |

`crypto-winner-scan` is **22× off**. The measured numbers exceed the cron on the other two because both workflows also
carried a `push` trigger for part of the window — every `push` run of theirs in the last 12 is a **failure** at
`73ce5df93` or `ce4e7c97e`, the two branch-push shas, while their scheduled runs all succeed. So a run count measures
**attempts**, including push, dispatch and retries, and it inflates whenever a trigger is added or removed mid-window.
Both workflows' schedules were also reduced today (2/hour → 1/hour for gainer; 4/hour → 2/hour for the watchdog), which
is exactly the kind of change that leaves a stale "runs/day" figure behind.

## The workflow the corpus's list omits is the busiest one
`meme-scanner-v2.yml` = **176 scheduled runs/day**, from three crons:

```
- cron: '6-59/10 * * * *'   # 144/day
- cron: '28 */3 * * *'      #   8/day
- cron: '29 * * * *'        #  24/day
```

## Three crons are not automatically drift — check `event.schedule` first
My first instinct was that the last two were leftovers from an earlier cadence and should be deleted. They are not:

```
L50:  if: github.event.schedule == '29 * * * *'       || …   # deploy PHP + Health Check
L84:  if: github.event.schedule == '6-59/10 * * * *'  || …   # Scan meme coins
L140: if: github.event.schedule == '28 */3 * * *'     || …   # Resolve past signals
L181: if: github.event.schedule == '28 */3 * * *'     || …   # Record daily snapshot
```

Three crons, three functions, branched on the schedule string. Deleting the two "extra" ones would have silently
disabled the hourly health check and the 3-hourly signal resolution, while every badge stayed green. The file even
documents the staggering: *"staggered off :26 to avoid 3-way collision"*.

**Rule: `grep 'event.schedule'` before touching any workflow with more than one cron.** A multi-cron file is either
drift or a multiplexer, and only that grep tells you which.

## The estate in one number
Summing cron-derived frequency over all **335 scheduled workflows** gives **3,464 scheduled runs per day**. 28 of those
workflows also carry a `push` trigger, so their real rate is cron + one run per push (~40/day on this repo).

Method: parse `on.schedule[*].cron`, expand each field (`*`, `a,b`, `a-b`, `*/n`, `a-b/n`), multiply minutes × hours, and
divide by 7 for Sunday-only crons. Deliberately computed from cron, not from run counts, for the reason above.

## Ranked top 15 (cron-derived)
1. **meme-scanner-v2.yml** — 176.0/day — `['6-59/10 * * * *', '28 */3 * * *', '29 * * * *']`
2. **realtime-challenge.yml** — 96.0/day — `['12-59/15 * * * *']`
3. **signal-engine.yml** — 49.0/day — `['39,9 * * * *', '40 2 * * *']`
4. **alpha-gainer-capture.yml** — 48.0/day — `['40,10 * * * *']`
5. **alpha-quant-stack.yml** — 48.0/day — `['5,35 * * * *']`
6. **claudes-test-portfolios.yml** — 48.0/day — `['46,16 * * * *']` *(+ push)*
7. **cross-aggregator.yml** — 48.0/day — `['31,1 * * * *']`
8. **crypto-intraday-sim.yml** — 48.0/day — `['7,37 * * * *']`
9. **deploy-riseoftheclaw.yml** — 48.0/day — `['49,2 * * * *']`
10. **momentum-catcher.yml** — 48.0/day — `['42,12 * * * *']`
11. **now-scanner.yml** — 48.0/day — `['34,4 * * * *']`
12. **ops-log-audit.yml** — 48.0/day — `['5-59/30 * * * *']` *(+ push)*
13. **polymarket-signals.yml** — 48.0/day — `['2,32 * * * *']`
14. **quan-engine-live.yml** — 48.0/day — `['43,13 * * * *']`
15. **regime-terminal.yml** — 48.0/day — `['36,6 * * * *']`

Full table: `_state/frequency-by-cron-2026-12-09.json` (335 scheduled workflows, 3462 runs/day total).

## The two questions this answers
- *What are the most frequent jobs?* Not the ones the corpus listed. The busiest single workflow is `meme-scanner-v2`
  at 176/day; the busiest cadence class is "every 2 minutes to 30 minutes" (16 workflows at 48/day each).
- *Can their frequency be reduced?* Not by deleting crons blindly — that is how a multiplexer gets broken. The
  defensible reductions are the ones with a measured output consumers actually wait on, and this estate has already
  lost one candidate: `meme-scanner-v2`'s 144/day scan is the load-bearing part of the file, while
  `2hour_challenge`'s 43 h/month produced a file nothing reads.

## Validations pending
`e2e59c6995` (12:10Z tick), `1374a925f9`, `abcf363af2`, `4ca9d3e8c7`, `0b8386b0e7`.
