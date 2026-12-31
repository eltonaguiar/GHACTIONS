# value_screener_weekly - badge re-evidencing (batch 13, 2026-12-31)

- **Verdict:** GREEN_VERIFIED
- run: 52242127936 (schedule, main, success, 2026-12-28T07:00Z)
- workflow: .github/workflows/value_screener_weekly.yml
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines)

```text
2026-12-28T07:00:03.2049415Z 2026-12-28 07:00:03,204 INFO __main__: Wrote 22 picks to alpha_engine/data/value_screener_picks.json
2026-12-28T07:00:03.3420144Z Fresh picks: alpha_engine/data/value_screener_picks.json generated_at=2026-12-28T07:00:03.201862+00:00 n_emitted=22
2026-12-28T07:00:17.4022938Z [main 23c1d3db588] chore(ueps): value screener run 2026-12-28 [skip ci]
```

## Mechanism

Screener built 49 inputs from a 51-ticker universe, wrote 105 picks to active_picks.json and 22 to value_screener_picks.json, passed its own freshness gate (Fresh picks ... n_emitted=22), and committed 23c1d3db588 which was pushed on attempt 1.

## Next run must show

next weekly run prints "Fresh picks: ... n_emitted=<n>" and pushes a chore(ueps) commit.

## Superseded

Previous latest review was replaced; its history remains under reviews/.
