# 2026-12-10T10:55Z — `ingest_regime` writes land now, and the merge preserved the fields

Run `48525296423` (`worldclass-intelligence`, `completed success`, dispatched on `main` after #1977):

```
2026-12-10 10:51:02 [utils] WARNING: POST ingest_regime received a flat payload; wrapped it as {'market': ...}
                    (the endpoint requires that shape) - fix the caller to post ...
2026-12-10 10:51:02 [utils] INFO: POST ingest_regime: OK — {'ok': True, 'regime': 'bull', 'composite': 68,
                    'hurst': 0.5894, 'hurst_regime': 'trending'}
2026-12-10 10:51:16 [utils] WARNING: ... (second caller)
2026-12-10 10:51:16 [utils] INFO: POST ingest_regime: OK — {'ok': True, 'regime': 'bull', ...}
```

**Zero occurrences of `Missing market data`**, where the previous run had one per caller.

## Why `ok: true` alone would not have been enough

The earlier fix would have "passed" if the write merely stopped erroring. The response proves the merge:

- `hurst: 0.5894` and `composite: 68` are values the caller never sent - they came from the `get_regime` read-merge, so a
  flat caller no longer blanks the fields it does not own. A bare `{"market": {...flat...}}` wrap would have replaced the
  object and dropped them.
- `regime: 'bull'` is the server's recomputed state, so the write actually took effect.

## What stays visible

The `WARNING` line names the caller on every write. Seven scripts still post flat payloads
(`congress_tracker`, `cusum_detector`, `finbert_sentiment`, `hyperparam_optimizer`, `options_flow`, `regime_detector`,
`transfer_entropy_analyzer`); they work now, and the log says so out loud rather than pretending they were fixed at
source.

## Also closed this cycle

`genome-daily-pipeline` run `48519081761`: `completed success`, and `findtorontoevents.ca/genome/` and
`tdotevent.ca/genome/` serve byte-identical content (39,267 B, sha256 `1f877724fe4b2d5a...`). See
`reports/genome-530-closed-2026-12-10T1050Z.md`.
