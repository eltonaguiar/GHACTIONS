# The workflow behind 98% of the live loss says "52.5% WR, +41% PnL" in its own header — 2026-12-09 (wakeup 39)

## What `ml-battleground-f` actually is
Not a scanner. Its own comment block:

> `# RE-ENABLED 2026-03-13: System F has 52.5% WR, +41% PnL wrongly killed in blanket disable.`
> `# This is a SYNC job only (fetches from external CLAWSOFDOOM repo), not a scanner.`

```yaml
on:
  schedule:
    - cron: '29 * * * *'     # hourly
```

It downloads `raw.githubusercontent.com/eltonaguiar/CLAWSOFDOOM/main/docs/{active,closed,picks}.json`
and pushes them into `ml_battleground/system_f_clawsofdoom/data/` and the audit trail. **The picks that
account for 98% of the live loss are not generated in this repository at all** — they are imported hourly
from another repo and relabelled `source_system = ml_bg_system_f`.

## The claim versus the closed book
| | claimed (workflow header) | measured (198 live closed picks) |
|---|---|---|
| win rate | **52.5%** | **28.3%** |
| PnL | **+41%** | **−437%** cumulative, −2.21%/trade |
| profit factor | - | **0.46** |

Exits: **142 `SL_HIT` / 198 (71.7%)**, 56 `TP_HIT` (28.3%) — the win rate and the exit split agree,
so this is not a classification artifact.

## Mechanism: it is one bet, resolved in batches
- **198 of 198 are LONG.** No shorts at all.
- Symbols are blue-chip crypto only: DOGE 25, SOL 23, DOT 22, ETH 20, BTC 20, AVAX 19.
- The per-day series is bimodal — entire days at **0% WR** (2026-11-20 n=17 −5.61%; 2026-12-04 n=23
  −6.65%) and entire days at **100% WR** (2026-12-06 n=8 +7.63%).

That pattern is what a batch of same-direction positions with tight brackets looks like when the whole
batch resolves on one market move, not what per-trade selection skill looks like. The realised WR is
close to "how many of these days did crypto go up", and it went down more often.

## So: harm in keeping it enabled? Yes, and it is the largest single harm measurable here
- It is **98% of the live loss** (−437 of −447 cumulative across 1,465 live picks).
- It runs **hourly** (24 dispatches/day, 192 runs in the export window, 0% workflow failure) — so it
  refreshes the losing supply continuously.
- Its verdict is **`GREEN_VERIFIED`** in the corpus, correctly: the job runs, the step writes, nothing is
  masked. This is the rubric's blind spot in one line — **green means the job works, not that its output
  is worth producing.**
- The repo already bans it in one place: `HF_GATE_EQUITY_BANNED_SOURCES` includes `ml_bg_system_f`. The
  ban is scoped to the High-Conviction equity feed; its **crypto** picks are still live.

## Modified approach (what I would do, not what I did)
1. **Shadow it.** The fleet already shadows 77% of crypto rows; system F has 0% shadow. Forcing
   `shadow=true` on `source_system=ml_bg_system_f` at ingestion costs one predicate and preserves the
   data for evaluation without letting it into the live book.
2. **Enforce the existing floor instead of a new one.** `quality_gates.py` already applies a per-class
   forward-WR floor for non-crypto once `forward_trades >= 20`. System F has 198 forward trades at 28.3%.
   A WR floor applied to *crypto* sources with sufficient forward sample would have stopped this without
   any new mechanism.
3. **Re-check the justification when a workflow is re-enabled.** The comment states a number nobody has
   revisited since March. A re-enable should carry the sample and the date it was measured, and a test
   should fail when the live number diverges from the claim.
4. **Supply-chain note.** An hourly import from an external repo into the audit trail means the content
   displayed and traded here is controlled outside this repository. Whatever upstream does to its
   `docs/*.json` lands here within the hour.

## Not done
I did not flip the shadow flag or edit the gate: both change what the product shows, and the measurement
above is the case for it, not the authority to do it. It is also the other seat's lane — `ml-battleground-f`
is not a corpus defect.
