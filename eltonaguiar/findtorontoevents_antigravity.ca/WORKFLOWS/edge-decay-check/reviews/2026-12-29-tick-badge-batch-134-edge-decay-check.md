# Badge batch 134 - edge-decay-check

- **Verdict:** GREEN_VERIFIED
- **Run:** [52470918280](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52470918280) (latest, conclusion success)
- **Reviewed:** 2026-12-30T01:45:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint (`gh run list --workflow edge-decay-check.yml`); log read from `gh run view 52470918280 --log`.

## Mechanism

The rolling edge monitor measured the UNTIERED tier (recent_n 122 vs baseline_n 336) and found no decay - recent win rate 42.6% against a 17.0% baseline, i.e. -25.66pp "decay" is an improvement. Tiers A and B are INSUFFICIENT_DATA (recent_n 1, baseline_n 0) so their green is an unfailable check, not evidence. The report was uploaded (403 B, ID 18124660040) and pushed. Note: --fail-on-alert was armed on this scheduled run and did not fire, consistent with UNTIERED being OK.

## Cited runtime evidence (verbatim)

```
2026-12-29T07:14:28.9719985Z   UNTIERED   {'status': 'OK', 'recent_wr': 0.4262, 'baseline_wr': 0.1696, 'decay_pp': -25.66, 'recent_n': 122, 'baseline_n': 336, 'as_of_utc': '2026-12-29T07:14:28.960918Z'}
2026-12-29T07:14:30.0029383Z Artifact edge-decay-report successfully finalized. Artifact ID 18124660040
2026-12-29T07:14:47.1801115Z Pushed successfully on attempt 1
```

## What the next run must show

Tiers A/B moving off INSUFFICIENT_DATA as they accumulate picks; UNTIERED staying OK or the job failing loudly if it decays.
