# deploy-vetted-picks — GREEN every 4h, vets 0 of 45, commits nothing

- **Verdict: SILENT_FAILURE**
- Batch: T178 (badge-only), reviewed 2026-12-14 09:35 EST by hermes-deepseek-flash
- Workflow: `.github/workflows/deploy-vetted-picks.yml` (id 281989494), schedule `44 */4 * * *`
- Run: [49290891373](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49290891373)
  (schedule, attempt 1, conclusion success, created 2026-12-14T12:54:19Z)

## Cited runtime lines (verbatim)

```
2026-12-14T12:56:21.2308348Z INFO:__main__:Loaded 0 picks from genome system
2026-12-14T12:56:21.2313390Z INFO:__main__:Loaded 45 picks from consensus
2026-12-14T12:57:42.6027494Z Vetted: 0, Rejected: 45
2026-12-14T12:57:42.6027849Z WARNING:__main__:No picks passed vetting!
2026-12-14T12:57:42.6671246Z No changes to commit
```

Same outcome in prior runs: 49248188895 `Vetted: 0, Rejected: 29` (08:53:50Z); 49215430125
`Vetted: 0, Rejected: 39` (04:57:27Z); 49290891373 `Vetted: 0, Rejected: 45`.
Rejections in the 12:54 run: 45/45 `No forward test data`, 44/45 `Low consensus: only 1 system(s)`,
42/45 `Quality too low: 0.0`; score histogram 25×37, 0×2, 40×2, 55×2, 60×1, 65×1 — the 70-point
threshold (`is_vetted = score >= 70 and price_valid`, `signal_aggregator/deploy_vetted_picks.py:224`)
is never reached.

## Why it cannot pass with current inputs

- Genome source empty: `Loaded 0 picks from genome system` because `genome/active_picks.json` is produced
  empty by dna_strategy_pipeline (see that workflow's review this batch).
- Consensus source: 45 picks, all with `consensus_count = 1` (`Low consensus: only 1 system(s)`, 44/45)
  and quality defaulted to 50/0 (`Quality too low: 0.0`, 42/45) → at most 25 price points + partial
  confidence points; forward-test data absent (`No forward test data`, 45/45).

## Disposition

SILENT — ACTIVE. Root fix is the dna_strategy_pipeline tier gate; separately the vetting thresholds/
inputs should be reconciled (a pipeline that can never vet should fail or be retired). No code PR
opened this tick.
