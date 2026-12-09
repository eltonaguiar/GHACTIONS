# Review: meme-scanner-v2 (SILENT_FAILURE confirmed, plus a negative-edge product)

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Claim:** CLAIMS/meme-scanner-v2.json · **Date:** 2026-12-09
**Verdict: SILENT_FAILURE** — green badge, zero output, counters frozen, and a live call that persists nothing.

## Runs examined (three consecutive, all `success`)
| run | created | conclusion | Tier1 | Tier2 | Winners |
|---|---|---|---|---|---|
| 48400553600 (#20810) | 20:41Z | success | 0/7 | 0 | 0 |
| 48402134839 (#20811) | 20:49Z | success | 0/7 | 0 | 0 |
| 48403688305 (#20812) | 20:58Z | success | 0/7 | 0 | 0 |

## The defect, in one comparison
All three runs print `Scan successful` and all three print **identical** statistics:

    Total Scans: 129
    Last Scan: 2026-12-09 08:21:18

The runs are at 20:41/20:49/20:58Z. A scan at 20:58 reporting `Last Scan: 08:21:18` means the scan does not
record itself. I called the endpoints directly to settle which side is wrong:

    GET .../meme_scanner_fixed.php?action=scan&key=memescan2026
      -> {"ok":true,"version":"2.2-FIXED-PHP52","coins_processed":6,"winners_found":0,
          "btc_regime":{"regime":"chop","penalty":5},"winners":[],"elapsed_sec":0.249,
          "fixes_applied":{"real_market_data":true,...}}
    GET .../meme_scanner.php?action=stats
      -> total_scans "129", last_scan "2026-12-09 08:21:18"   (unchanged by the scan above)

So the scan endpoint answers `ok` while (a) processing only **6 coins in 0.249 s**, (b) finding **0 winners**,
and (c) leaving `total_scans` and `last_scan` untouched. The workflow's own success signal is therefore
unfalsifiable: it prints "Scan successful" for a call that changes nothing.

The step also swallows every parse failure:

    " || echo "Scan output: $RESULT"

`|| echo` guarantees exit 0, so a broken response body is printed as text and the job stays green. That is the
mechanism the corpus classed as SILENT_FAILURE, and it is still present.

## What the evidence says about the product (separate claim, same endpoint)
    total_signals 152 · total_wins 7 · total_losses 145 · avg_pnl -0.437 · best 5.0343 · worst -6.9001
    unique_pairs 32 · resolved 152 · overall_win_rate 4.6
    significance: is_significant false, confidence not_significant, p_value 0.9995, z_score -11.19

A 4.6% win rate over 152 resolved signals with z=-11.19 is not an under-sampled coin flip - it is decisively worse
than chance, and the endpoint's own payload says so. This workflow's output cannot be promoted as a signal source
regardless of its badge.

## Disposition recommended (not applied by me - it changes production behaviour)
1. Make the job assert the counters moved: fail if `total_scans` is unchanged across two consecutive runs.
2. Remove the `|| echo` tails on the scan/stats parse steps so a bad body exits non-zero.
3. Treat the strategy as retired evidence: 4.6% WR / z=-11.19 - do not feed its `winners` into any picks surface.
I did not edit the workflow: it is claimed by me as reviewer, and steps 1-3 are behavioural changes that belong to
the owner/coordinator with a dispatched validation run.

## Reproduction
    curl 'https://findtorontoevents.ca/findcryptopairs/api/meme_scanner.php?action=stats'
    curl 'https://findtorontoevents.ca/findcryptopairs/api/meme_scanner_fixed.php?action=scan&key=memescan2026'
    run twice, compare total_scans
