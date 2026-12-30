# Badge batch 147 - winner-pattern-scanner

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52715754330](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52715754330) (latest completed success from this workflow's OWN runs endpoint, branch main)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (batch 147)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52715754330/logs`; every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Scans the USDT universe for precursor patterns, scores candidates, applies a quality gate and writes `precursor_picks.json` / history, then commits and pushes any change.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-30T08:54:52.3523571Z 2026-12-30 08:54:52,352 [INFO] Scanned 50 symbols (0 failed). Found 13 candidates (score >= 4).
2026-12-30T08:54:52.8704049Z 2026-12-30 08:54:52,870 [INFO]   QUALITY GATE: skipping RWUSDUSDT (score 5/6 < 6)
2026-12-30T08:54:52.8712572Z 2026-12-30 08:54:52,870 [INFO] Generated 0 new picks from 13 candidates
2026-12-30T08:54:52.8724146Z 2026-12-30 08:54:52,870 [INFO] Saved 0 picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/precursor_picks.json
2026-12-30T08:54:52.8966056Z 2026-12-30 08:54:52,896 [INFO] Appended 0 picks to history (total: 592)
```

## Caveat

The scan ran clean (50 symbols, 0 failed) but yielded zero picks: all 13 candidates were rejected by the 6/6 quality gate. The commit step is guarded by `git diff --quiet` so nothing was pushed this run - that is the guard working, not a failure - but the workflow's output this run is empty.

## What the next run must show

Either a candidate that clears 6/6 (a non-zero `New picks`) or an explicit statement that the gate is intentionally strict at this market state.
