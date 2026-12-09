# Where the financial workflows' output actually goes — 2026-12-09 (wakeup 150)

Method, stated so the numbers carry their population: 155 workflow files whose name matches
pick|signal|scan|portfolio|trade|pnl|crypto|stock|equit|forex|bond|commodit|futures|market|alpha|predict|price|ohlcv|regime.
For each, the literal paths in its `git add` lines, tested against **8 ingest/page sources**
(`dashboard_generator.py`, `feed_health_monitor.py`, `quality_gates.py`, `feed_hygiene.py`, `feed_membership.py`,
`feed_health_check.py`, `template.html`, `hc_filter.js`) and **416 other workflow YAMLs** — each producer excluded
from its own search, because a `git add` line is not a reader.

## The funnel
| | |
|---|---|
| financial-ish workflows | **155** |
| write a data file the ingest/pages name | **58** |
| write files no ingest source names | 40 |
| … of those, read by another workflow | 14 |
| … **read by nothing outside their own producer** | **26** |
| commit no literal data path at all | 57 |

## Three different failure shapes, each with evidence

**1. Emits nothing.** `non_crypto_agent/data/equities_picks.json`, committed today 13:22:24Z by a **successful**
scheduled run:
```json
{"agent":"equities","timestamp":"2026-12-09T13:22:12","total_raw":0,"quality":0,
 "status":"EMPTY","symbols_tracked":35,"strategies_run":12,"picks":[]}
```
35 symbols × 12 strategies → **zero raw candidates**. The README attributes the EQUITY supply gap to a lack of
emitted rows; for this agent that is literally, measurably true.

**2. The gate blocks everything.** `non_crypto_agent/data/forex_picks.json`, 08:35:41Z:
```json
{"agent":"forex","total_raw":17,"quality":0,"symbols_tracked":21,"strategies_run":8,
 "live_performance_note":"Live WR: 29.9% (44/147 closed) - forex_macro_gate now blocks high-vol spikes",
 "picks":[]}
```
17 candidates, **0 pass quality**, and the file says why: a 29.9 % live win rate over 147 closed trades. That is a
gate doing its job, not a broken pipeline — and it means "more FOREX rows on /audit" is not a plumbing problem.

**3. Real rows, no reader.** `alpha_engine/data/gainer_capture_picks.json` holds **4 live picks** right now —
`{"symbol":"DODOUSDT","signal_type":"BUY","direction":"LONG","entry_price":0.03673,"take_profit":0.0385665,
"stop_loss":0.0337916,"confidence":0.77,...}` — and no ingest module, no page and no other workflow names the file.
Four actionable crypto picks are committed on a schedule and reach nothing.

**4. Declared but absent.** Three of six sampled orphan paths do not exist in the repository at all —
`momentum_tracker_picks.json`, `commodity_cot_contrarian_signals.json`, `feature_signals.json`. The workflows
`git add` paths that never materialise, which is neither a pass nor a failure unless someone looks.

## This is not a new discovery, and that is the point
`docs/ORPHAN_PAYLOAD_SCAN.md` (2026-03-25) already found **43 true orphan files** (713 items, ~966 KB) and **17
systems active-but-not-in-dashboard**, and it named `momentum_tracker_picks.json` as HIGH PRIORITY "INTEGRATE —
actively generated, fresh data". Nine months later that file is not integrated (it gained a tools reference, not an
ingest), and the class has simply persisted.

What this pass adds is **producer attribution**: the March scan counted files, so nobody owned the finding. "26 named
workflows write data nothing reads" is a work queue; "43 orphan JSON files" is an observation.

## Answering the question directly
- **Do they provide value?** 58 of 155 feed the audit payload. 26 write to a git commit and nowhere else. For
  EQUITY the honest answer is "nothing to provide yet" (0 raw). For FOREX the gates are correctly refusing rows at
  a 29.9 % win rate.
- **Where does the output go?** For the 26: into the repository, on a schedule, unread.
- **Would wiring them help?** Not uniformly. `gainer_capture_picks.json` would add 4 rows today;
  `equities_picks.json` and `forex_picks.json` would add zero. Plumbing is the wrong first move for the last two.

## Recommendation, per case
1. **Integrate** the orphan outputs that carry rows: `gainer_capture_picks.json` (4 now), `incubator_picks.json`
   (1.7 KB), `social_traders.json` (1.4 KB).
2. **Stop the hourly commits** for the ones that emit `[]` and are read by nothing — that is pure commit noise in a
   repo already pushing ~19 commits per 44 minutes.
3. **Do not "fix" the forex pipeline.** 29.9 % over 147 closed trades is a result, not a defect; the gate is the only
   thing standing between that edge and the displayed book.
4. **Delete or correct** the `git add` paths that never materialise, so a green workflow stops implying it delivered
   a file.

## Rules this adds
1. *A `git add` line is not a consumer* — measure readers, and exclude the producer from its own search.
2. *"No reader" and "no rows" are different defects* — one is plumbing, the other is either an empty scanner or a
   working gate, and they need opposite responses.
3. *Attribute a finding to an owner or it will survive nine months* — the file-level scan was correct and unowned;
   naming the 26 workflows turns it into work someone can take.
4. *A green scheduled run that commits `[]` is a cost, not a deliverable.*
