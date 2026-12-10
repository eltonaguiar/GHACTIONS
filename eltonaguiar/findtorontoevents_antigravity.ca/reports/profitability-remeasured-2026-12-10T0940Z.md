# 2026-12-10T09:40Z — re-measured on the current payload: no producer is net-positive, one is 0.04 points short

Payload `generated_at 2026-12-10T09:24:56Z`, **20.37 MB raw / 1.08 MB gzipped**. `picks.recent_closed` = **3,500** rows,
**17** producers, **7** with N >= 30 carrying **97%** of all rows. Cost model: **0.24%** round-trip.

| producer | N | WR% | mean % | net after cost % | sum % |
|---|---|---|---|---|---|
| `kimi_riseoftheclaw` | 1,755 | 41.6 | -0.307 | **-0.547** | -539.2 |
| `luxalgo_filters` | 953 | 39.7 | -0.032 | **-0.272** | -30.8 |
| `battleground` | 209 | 53.6 | **+0.202** | **-0.038** | +42.3 |
| `ml_bg_system_f` | 198 | 29.3 | -2.083 | **-2.323** | -412.4 |
| `alpha_engine` | 159 | 30.8 | -0.543 | -0.783 | -86.4 |
| `crypto_signal_engine` | 67 | 11.9 | -0.675 | -0.915 | -45.2 |
| `super_signals` | 62 | 38.7 | -1.310 | -1.550 | -81.2 |

All rows: mean **-0.309%**, after cost **-0.549%**.

## The one thing worth saying

**Net-positive producers with N >= 30: none.** But `battleground` is the only producer with a *positive gross*
expectancy - **+0.202% per trade over 209 closed rows, 53.6% win rate** - and it lands **0.038 points short** after a
0.24% round-trip. Its gross sum is **+42.3%** while `kimi_riseoftheclaw` loses **-539.2%** gross across 1,755 rows.

That is the whole financial picture in one line: the edge, where it exists, is smaller than the friction, and the volume
leader is not the one with the edge. `ml_bg_system_f` is the worst by a distance (-2.083% mean on 198 rows) and
`crypto_signal_engine` wins 11.9% of the time.

## What changed since the last measurement

Earlier this arc (28.9 MB payload) the same three producers carried 88% of decided rows with N=1,773 / 1,070 / 209. Now it
is 1,755 / 953 / 209 over 3,500 rows - the ranking is stable, the sample shifted by a few rows, and the conclusion did not
move. `picks.active_raw` also shrank **4,897 -> 1,597 rows (13.12 -> 4.50 MB)**, so the payload reduction since the
single-flight loader is real: 28.9 MB -> 20.4 MB raw, and 1.27 -> 1.08 MB on the wire.

## Not a defect, checked

`picks.active` contains 4 rows with `_gate_passed: False`. Those carry `_below_gate: True` - the per-class visibility
floor tags them rather than hiding them, and `template.html:7795` renders a badge for exactly that flag. By design, and
already surfaced.
