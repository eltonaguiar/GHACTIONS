# /audit was 4 hours stale: one optional source aborted the whole payload — 2026-12-09 (wakeup 26)

## The symptom, measured
| surface | stamp at 05:26Z |
|---|---|
| `/audit/data/dashboard_data.json` (the published payload) | **2026-12-09T01:25:03Z** |
| `audit_dashboard/data/picks_now_live_pnl.json` | 2026-12-09T04:32:28Z |
| `audit_dashboard/data/picks_now_track_record.json` | 2026-12-09T04:34:45Z |
| `docs/strategy_hub/panel_freshness.json` | 2026-12-09T04:24:29Z |

The pick pipeline was current; the published page was **four hours behind**. That is exactly the
"does the output reach /audit" question answered in the negative for one cycle.

## The cause
`audit-dashboard` scheduled run **48220442829** (03:22Z) failed at the first real step:

```
File "audit_trail/dashboard_generator.py", line 9563, in collect_all_picks
    if gm_stocks and gm_stocks.get("consensus_picks"):
AttributeError: 'list' object has no attribute 'get'
```

`data/goldmine/stock_picks.json` was rewritten at **02:22:31Z** by "Update goldmine data - 2026-12-09
02:21 UTC [skip ci]" as a **bare list of 19 picks** with a different schema
(`rank/ticker/conviction/score/entry_price/shares/stop_loss/take_profit/risk_reward`). The previous
shape was a dict carrying `consensus_picks`, which is all this block reads. The 00:36 run succeeded;
the 03:22 run hit the new shape.

Because the payload step threw, **every downstream step was skipped** - including "Commit updated
data" - so nothing republished. The "Verify deploy freshness" step then failed on the stale payload,
which is the gate working correctly: it refused to call a 4-hour-old payload fresh.

## The fix (`e8419d1b`)
A bare list is accepted, logged with its row count, and that optional source is skipped:

```python
if isinstance(gm_stocks, list):
    log.warning("  goldmine stock_picks.json is a bare list (%d rows) with no "
                "consensus_picks array - skipping this optional source; the producer "
                "schema needs to be settled", len(gm_stocks))
    gm_stocks = {}
```

**Deliberately not mapping the new keys.** `conviction` and `score` are not `avg_score` /
`consensus_count`; inventing a confidence scale would publish goldmine rows whose meaning nobody has
defined. One optional source must not be able to take the whole published surface down, but neither
should it be silently reinterpreted.

## The remaining (producer) question
The root cause is upstream: a data job changed the **shape** of a file another component reads, with
`[skip ci]` so no test saw it. Two things worth settling:
1. which schema owns `data/goldmine/stock_picks.json` - the dict with `consensus_picks`, or the new list;
2. whether a `[skip ci]` data job should be able to change a *shape* without any consumer test running.

This is the same family as the duplicate-key startup failures and the merge-tree config duplicate: a
producer changed something a consumer silently depended on, and the failure surfaced far from the edit.

## Validation
`audit-dashboard.yml` dispatched (**workflow_dispatch**, uncancellable). **What the next run must show:**
`generated_at` on the published payload later than `2026-12-09T01:25:03Z`, and "Verify deploy freshness"
green. Note this workflow takes ~45-50 min end to end (00:36 run -> 01:25 stamp), so the verdict lands
in a later cycle.
