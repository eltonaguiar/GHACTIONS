# Schedule frequency — measured, not assumed (2026-12-10T04:25Z)

## Two numbers, and why both are needed

| measure | value | how |
|---|---|---|
| **Asked** | **3,499 runs/day** | cron arithmetic over 346 scheduled workflows (each field expanded, DOM/DOW honoured) |
| **Delivered** (top 3) | 150 / 89 / 49 in 24h | the per-workflow runs API |
| **Repo-wide census** | **not obtainable** | `GET /actions/runs?created=>=...` caps at **1,000 results**; this repo exceeds that in a day |

The 1,000-result cap is a hard measurement limit, and it is why a "runs per day" figure must always name its method. Cron
arithmetic is exact for the ask; the per-workflow API is exact per workflow; nothing here is a page-cap estimate.

## The top of the ask

| workflow | asked/day | delivered 24h | failures 24h | cron |
|---|---|---|---|---|
| `meme-scanner-v2` | 176 | **150** | **28 (19%)** | `6-59/10 * * * *` |
| `realtime-challenge` | 96 | **89** | 2 | `12-59/15 * * * *` |
| `crypto-signal-engine` | 49 | (file name differs — not enumerated) | — | `39,9 * * * *` |
| `crypto-intraday-sim` | 48 | **49** | 3 | `7,37 * * * *` |
| 11 others | 48 each | — | — | `2 per hour` |

## What was reduced, and why that one

`meme-scanner-v2` scan: `6-59/10` (144/day) -> **`7 * * * *`** (24/day). Total **176 -> 56 runs/day**; expected failures
**~28 -> ~5/day**.

Three facts decide it, all measured today:

1. **The deploy cron is hourly** (`29 * * * *`). Data younger than an hour is never served, so 143 of the 144 daily scans
   produce nothing a visitor can see.
2. **The cadence bought no freshness.** `meme_scanner.php?action=stats` reports `data_freshness` CRITICAL with
   `last_scan 2026-12-09 21:39` while 144 scans/day run — and 28 runs/day fail on
   `::error:: data_freshness is not fresh`. Scanning more often does not make a broken scanner fresher.
3. **The output is not worth it.** 153 signals over 130 scans, **4.6% win rate**, **-0.434%** average.

## The trap in the change

```yaml
- name: Scan meme coins
  if: github.event.schedule == '6-59/10 * * * *' || inputs.action == 'scan' || inputs.action == 'full'
```

The step is guarded by the **literal cron string**. Changing the cron alone leaves a guard that can never match: the step
would never run on schedule, nothing would fail, and the only symptom would be the staleness the workflow exists to
report. Both were changed together.

## New rule Q12 `schedule-string-drift` (P1)

Flags an `if: github.event.schedule == '<cron>'` naming a cron the file does not schedule. P1 because it fails open —
a permanently skipped step under a green badge.

- self-test pins: dangling fires, matching is silent
- **repo measurement: 0 findings.** Prevention, not discovery. It caught this very edit before it shipped.

## Verified

- every `github.event.schedule` reference in the file is a live cron (mechanical check)
- YAML parses; steps still 9
- post-merge dispatch **`48471264081`** = **success**, `Scan meme coins` ran, stats printed
  `Total Signals: 153 / Win Rate: 4.6% / Data Freshness: CRITICAL`, and the dispatch trigger **warned** rather than failed
  (trigger-scoped exit, per PR #1866)
- the immediately preceding schedule run `48471097161` (04:19:34Z) still failed — it fired under the old cron, one minute
  before the merge landed, which is expected and is the last of that cadence

First scheduled fire under the new cron: the next `:07`.

## What is not reduced

`realtime-challenge` (96/day, 89 delivered, 2 failures) is the obvious next candidate but has not been reviewed: its
purpose and what it writes are unknown, so throttling it would be a guess. That is the next item.

The underlying `meme-scanner` defect — a scanner whose data has not advanced since 2026-12-09T21:39 — is **not fixed** by
this change. Fewer probes report the same true failure; the scanner still needs repair on the PHP side.
