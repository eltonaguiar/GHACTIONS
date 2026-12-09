# Frequency measured two ways: the run-count leader is not the capacity problem — 2026-12-09 (wakeup 101)

The corpus asks "what are the most frequent jobs, can their frequency be reduced?". Measured from the Actions API
rather than the usage export (whose window has no dates).

## Axis 1 — run count: `meme-scanner-v2` at **153.6 runs/day**, not 96
| workflow | scheduled runs sampled | span | **observed rate** |
|---|---|---|---|
| `meme-scanner-v2` | 99 | 0.64 days | **153.6 / day** |
| `realtime-challenge` | 99 | 1.07 days | 92.5 / day |
| `tv-paper-tpsl-watchdog` | 99 | 1.12 days | 88.7 / day |

The inventory audit states *"highest computed rates are 96/day (tv-paper-tpsl-watchdog, crypto-winner-scan)"*. The
observed maximum is **153.6/day — understated by 60 %**.

**And it contains duplicate triggers.** Of 98 consecutive gaps, **6 are under 60 seconds** — `20:29:17 → 20:29:19`,
`00:45:50 → 00:45:53`, `01:29:35 → 01:29:50`, `06:45:16 → 06:45:54`, `09:34:53 → 09:35:22` — and every one of those
pairs succeeded. Gap histogram (seconds): `<60` 6 · `60–300` 12 · `300–660` 54 · `660+` 26.

**But it costs nothing:** mean **1.01 min/run**, 100 minutes over 99 runs = **1.7 h/day**. The busiest workflow in the
estate by run count is not a capacity problem at all.

## Axis 2 — capacity: `discord-bot` holds **exactly 1.00 slot, 99.7 % of wall clock**
Job-level (`jobs[0].started_at → completed_at`), six consecutive runs:

```
07 17:57 -> 07 23:38   341.4 min
07 23:38 -> 08 05:20   341.5
08 05:20 -> 08 11:02   342.1
08 11:02 -> 08 16:44   342.0
08 16:44 -> 08 22:26   341.8
08 22:33 -> 09 03:10   276.9  (cancelled)
```

Zero overlapping consecutive jobs, span 33.2 h, busy 33.1 h → **occupancy 99.7 %, average concurrent slots 1.00**.
Each job ends at its own `timeout 20400` (5 h 40 m): it is killed by design every cycle and the self-restart hands
off with no gap.

**A caution earned last cycle:** computing this from run-level timestamps gives **149.9 % coverage**, i.e. it looks
like 1.5 slots. That is the queue-time conflation again — run duration includes time waiting for a runner. Job-level
is the only correct occupancy measure, and it says 1.00.

## The rule
`run count` and `occupancy` are different questions. `meme-scanner-v2` is the busiest workflow and burns 1.7 h/day;
`discord-bot` runs 33 times in five days and holds 5 % of the pool permanently. Quoting one number for "most
frequent" hides which problem you have, and the two fixes are unrelated:

- **noise axis** (runs/day): fix `meme-scanner-v2`'s duplicate-instant triggers — 6 % of its fires are doubled;
- **capacity axis** (slots): move `discord-bot` off the CI queue, or budget the permanent slot.

## Corpus
`_state/cost-and-load-2026-12-09.json` gains a `frequency_measured` block with both measurements, the gap histogram,
the duplicate pairs, and the run-level-vs-job-level caution (commit `8ee93767`).
