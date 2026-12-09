# The last six ci-tests failures: signatures, and three contract disagreements — 2026-12-09 (wakeup 24)

Run `48233178754` (head `bd1bce6c`): **6 failed, 10,320 passed** in 421s. Down from 8 failed, and every
remaining failure is in two files I have not touched.

## test_prereg_bar.py (3)

| test | failure |
|---|---|
| `test_renderer_publishes_the_registrys_bars` | `KeyError: 'family_bars'` |
| `test_missing_denominator_exits_nonzero_and_publishes_unknown` | `KeyError: 'family_bars'`; `AssertionError: --check passed a registry it cannot price`; `assert 2 == 1`, `2 = hpf.main()` |
| `test_check_mode_gates_the_denominator_without_fetching` | `AssertionError: --check passed a registry it cannot price`; `assert 2 == 1` |

`hpf` is `tools/hub_prereg_forward.py` (40,586 B) — **not** `tools/prereg_bar.py`, which is where
`family_bars()` actually lives (L81). Two distinct problems:

1. **A missing key, not a missing feature.** `prereg_bar.family_bars(registry)` exists; the payload the
   test inspects does not carry a `family_bars` entry. Same shape as the panel-freshness failure I fixed:
   the assertion runs ahead of the artifact.
2. **An exit-code contract disagreement.** `hpf.main()` returns **2**; the test asserts **1**. Elsewhere in
   the file `hub_prereg_forward.py` refuses with `raise SystemExit("message")`, which is exit code **1**;
   `2` is the "cannot evaluate" code used by the other guards in this repo (`check_hub_regenerated.py`
   documents 0/1/2 explicitly). So the test is asserting "refused" while the code is answering "cannot
   evaluate" — **neither side is obviously wrong; they disagree about which case this fixture is.**

That second one should not be resolved by whoever is passing: returning 1 instead of 2 changes whether a
CI gate calls a registry "refused" or "unreadable", and this is a pre-registration tool where the
conservative answer matters.

## test_trade_unit_conformance.py (3)

| test | failure |
|---|---|
| `test_forward_runner_pins_its_n` | `KeyError: 'trade_definition'`, `KeyError: 'net_pct'`, `Failed: DID NOT RAISE SystemExit` |
| `test_forward_runner_counts_round_trips_when_a_generator_emits_legs` | `KeyError: 'net_pct'`, `Failed: DID NOT RAISE SystemExit` |
| `test_forward_runner_refuses_a_registry_without_the_unit` | `Failed: DID NOT RAISE SystemExit` |

Three separate missing pieces:
- the registry has no **`trade_definition`** key (this is TD-1, the round-trip-vs-legs unit);
- trade rows have no **`net_pct`**;
- the forward runner **does not refuse** a registry without the unit — it runs anyway.

The third is the dangerous one: a conformance test whose whole purpose is "refuse a registry that does not
declare its trade unit" is failing because the runner does not refuse. That is the gate being absent, not
the test being wrong.

## Why I am not changing these
- They are another seat's in-flight financial work (TD-1 was analysed separately: `round_trip`, C1 139 RT /
  556 legs, published 528 was a leg count).
- Three of the six are exit-code semantics and three are missing registry fields. Deciding them changes
  what a gate reports, and "make the test pass" is exactly how a gate stops gating.
- My last two unilateral changes in this area were both wrong and both reverted (the `*.json` removal, and
  deleting rather than moving the actionlint exemptions), which is a fair signal about my hit rate on
  other people's financial semantics.

**What would settle it:** a written decision on `hub_prereg_forward.main()`'s exit codes (is an unpriced
registry "refused"=1 or "cannot evaluate"=2), and whether a registry without `trade_definition` must abort.
Both are one-line decisions that make six tests and one gate unambiguous.

## Suite trend
8 failed -> 6 failed across my fixes today; 10,317 -> 10,320 passed. The two that cleared were the
pythonpath guard (87669c43) and the panel-freshness selector (2c17fcad).
