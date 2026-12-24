# dna_strategy_pipeline — SILENT_FAILURE holds; the "picks: 10" artifact belongs to another workflow

Reviewed 2026-12-24 11:30 EST (16:30Z). Verdict stays **SILENT_FAILURE** — no promotion.

## Why the earlier tick thought it could be promoted

The 2026-12-24 05:02 EST fleet review recorded a promotion candidate, on this evidence: the published
`genome/active_picks.json` on `main` carried `generated_at 2026-12-24T09:18:32Z` and **`picks`: 10 entries**,
which satisfies this slug's stated condition ("next run must show >0 entries in genome/active_picks.json picks[]").

That inference is wrong. The file has **two producers**, and the ten-pick body was not written by this workflow.

## Two producers, one path

`gh api 'repos/eltonaguiar/findtorontoevents_antigravity.ca/commits?path=genome/active_picks.json&per_page=8'`
shows the two commit messages alternating:

| commit time (UTC) | sha | message | picks in that commit |
|---|---|---|---|
| 2026-12-24T12:22:22Z | `ab2127af0` | Update DNA picks 2026-12-24-12:26 | **10** |
| 2026-12-24T12:35:24Z | `5092cce50` | Update active picks - [trending_up] | **0** (`metadata.total_picks` 3) |
| 2026-12-24T15:21:40Z | `11383abd9` | Update DNA picks 2026-12-24-15:21 | **10** |

- `Update DNA picks` is `genome-daily-pipeline.yml` (`git commit -m "Update DNA picks $(date +%Y-%m-%d-%H:%M) [skip ci]"`,
  stored `WORKFLOWS/genome-daily-pipeline/workflow.yml:291`), corpus verdict GREEN_VERIFIED.
- `Update active picks` is **this** workflow's `Generate Active Picks` step.

Counting `picks[]` at each of this workflow's recent commits: `5092cce50` → 0, `04ae33b72` (08:34Z) → 0,
`4f085af1d` (04:33Z) → 0. Counting at the sibling's commits: `66eb830da` (06:29Z) → 10, `fe498b194` (09:23Z) → 10,
`ab2127af0` → 10, `11383abd9` → 10.

So every four hours this workflow **overwrites ten live picks with an empty list**, and the hourly sibling
restores them. Between 12:35Z and 15:21Z today, all 397 non-writer readers of that path
(`meta.output_chain_auto.per_path.genome/active_picks.json.non_writer_readers`) saw `picks: []`.

## The run itself is unchanged

Run `51585827557` (schedule, created 2026-12-24T12:33:09Z, completed 12:37:43Z, conclusion **success**,
head `e72310747`), log verbatim:

```
2026-12-24 12:35:14,364 - GeneratePicks - INFO - Generating picks for symbols: ['BTC', 'ETH', 'SOL']
2026-12-24 12:35:23,383 - GeneratePicks - INFO - Generated 3 picks, written to genome/active_picks.json
2026-12-24T12:35:23.3912213Z Successfully generated 3 picks
2026-12-24T12:35:23.5234324Z Validation passed!
2026-12-24T12:35:24.0528815Z [main 8b96243f] Update active picks -  [trending_up] [skip ci]
```

and the file committed by that run (`5092cce50`) carries `picks: []` with `metadata.total_picks: 3` — the same
producer/consumer disagreement recorded on 2026-12-22. The root cause also survives verbatim: the validation block
is

```python
assert 'picks' in data, 'Missing picks'
for pick in data['picks']:
    ...
```

which runs zero iterations and prints `Validation passed!` on an empty list. A zero-pick run still cannot fail
this step, so the workflow will keep re-emptying the path on every schedule until the validation asserts a count.

## Verdict

**SILENT_FAILURE, unchanged.** The published artifact is non-empty at most moments only because a different,
green workflow writes the same path; this workflow's own product is empty. Promotion would have credited this slug
with another workflow's output.

## What would settle it

1. Make the validation step fail on `len(data['picks']) == 0` (or on `metadata.total_picks != len(picks)`), so a
   zero-pick run is red instead of green.
2. Fix `feed_hygiene` accepting 0/3 (`other=3` on 2026-12-22) — or if the picks are genuinely rejected, stop
   writing the file at all rather than publishing an empty one over a sibling's ten picks.
3. Two writers on one path is the underlying defect: `genome-daily-pipeline` and this workflow should write
   distinct files, or the empty writer must skip the write when it has nothing.

---

Evidence commands (all read-only): `gh api .../commits?path=genome/active_picks.json`,
`gh api .../contents/genome/active_picks.json?ref=<sha>`, `gh run view 51585827557 --log`.
