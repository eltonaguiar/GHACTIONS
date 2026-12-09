# Do the financial workflows provide value, and where does the output go? — 2026-12-09 (wakeup 7)

Measured, not inferred: every `active_picks*` / `picks_now*` JSON on main (51 files), with its last
commit time.

## Where the output actually goes — the /audit chain is live

These are committed **within hours** of now, and they are the documented `/audit` pipeline
(`emitter -> picks_now.json -> picks_now_model_finpredict_v4.json -> MySQL picks_now_tracker ->
picks_now_live_pnl.json -> /audit`):

| file | last commit |
|---|---|
| `audit_dashboard/data/picks_now_live_pnl.json` | 2026-12-09 03:37 |
| `audit_dashboard/data/picks_now_track_record.json` | 2026-12-09 03:37 |
| `audit_dashboard/data/picks_now_model_finpredict_v4.json` | 2026-12-09 01:28 |
| `alpha_engine/data/active_picks.json` | 2026-12-09 03:51 |
| `KIMI_RISEOFTHECLAW/data/active_picks.json` | 2026-12-09 03:58 |
| `battleground/data/active_picks.json` | 2026-12-09 03:54 |
| `rapid_fire_data/active_picks.json` | 2026-12-09 03:46 |
| `genome/active_picks.json` | 2026-12-09 03:49 |

So the answer to "does it feed findtorontoevents.ca/audit or one of its data sources" is **yes, and it
is current** — the audit payload is fed by 26 live pick files, several written within the last few
minutes.

## But half the declared pick sources are dead files

**51 picks files: 26 live (<=1 day), 25 stale.** The oldest are **199 days** old, all frozen on
2026-05-23:

```
199d  genome/data/contrarian_active_picks.json
199d  genome/data/hyperparam_active_picks.json
199d  genome/data/momentum_active_picks.json
199d  genome/data/multitf_active_picks.json
199d  genome/data/neat_active_picks.json
199d  ml_battleground/ensemble_data/active_picks.json
```

A further set are archive snapshots inside dated directories
(`2026-11-14/finpredict-v2.../`, `WIRED_IN/2026-11-15T0150Z_.../`), which are deliverables, not inputs.

**Consequence:** any statement of the form "N models feed the board" is roughly **2x wrong** if it
counts files rather than live writers. The honest number is **26 live producers**, and the genome
family named above has not contributed since May.

## Value judgement, stated carefully
- The pipeline is real and current, so the workflows are **doing work**, not dead code.
- Whether they produce *tradeable edge* is a separate question, and the repo's own audit answers it:
  0/23 hypotheses survived the out-of-sample / effective-N / capital gates, all 9 classes report
  `sizing_allowed: false`, and the dashboard's README warns that last-10 CRYPTO (~60% WR) sits on a
  long tail of ~38% over ~1,650 rows.
- So: **value = a live monitoring surface, not a proven edge.** The 25 stale files are the part that
  should be retired or explicitly marked, because they make the system look broader than it is.
