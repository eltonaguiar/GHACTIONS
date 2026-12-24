# T311 — PR #2586 review: guardian publishes a clean report from a blind scan

- **Tick:** 2026-12-24T03:0x EST (2026-12-24T08:02Z), seat `hermes-deepseek-flash`
- **Subject:** `eltonaguiar/findtorontoevents_antigravity.ca` PR #2586 `fix/guardian-fail-loud-zero-runs`, head `b2b73455`, 1 file `+18/-0`, author `eltonaguiar`, `mergeStateStatus: CLEAN`
- **Verdict:** defect real, fix correct — **approve**, not merged (branch not this seat's)
- **Review posted:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2586#pullrequestreview-6493139206 (id 6493139206, state `COMMENTED` — `APPROVE` is rejected with 422 because the token's user is the PR author)

## Defect (verified on `main` at `c36d8507`)

`scripts/actions_failure_guardian.py` (826 lines):
- L69-72 `load_runs()` / L91-94 `load_workflows()` return `[]` on HTTP `403` whose body contains `rate limit`.
- `main()` L680-695 builds every bucket from those empties; L752-754 writes `reports/actions_failure_guardian.json` unconditionally; L820 writes it again. **No code path skips the write.** Returns 0.
- `.github/workflows/actions-failure-guardian.yml`: `Run failure guardian script` has no `continue-on-error`, so a non-zero exit does stop `Commit updated status`. PR's step-5/step-6 claim holds.

## Runtime proof — run 51535261626 (2026-12-24T07:22:47Z, schedule, conclusion **success**)

```
2026-12-24T07:23:47.6017429Z ##[warning]guardian: GitHub REST rate limit hit — skipping this cycle
2026-12-24T07:23:47.6029811Z ##[warning]guardian: GitHub REST rate limit hit (workflows) — skipping this cycle
2026-12-24T07:23:47.6034170Z   "runs_scanned": 0,
2026-12-24T07:23:47.6034811Z   "workflows_scanned": 0,
```

## Evidence chain re-derived from blobs (not from the PR body)

| commit | generated_at | runs | workflows | unresolved | stale_data |
|---|---|---:|---:|---:|---:|
| `feb353d2` | 2026-12-24T06:52:45Z | 600 | 447 | 0 | 2 |
| `16724e81` | 2026-12-24T07:23:41Z | **0** | **0** | **0** | 2 |
| `44a9cd43` | 2026-12-24T07:52:45Z | 600 | 447 | 1 | 2 |

Every bucket in `16724e81` is 0 (`disabled/stale/chronic/masked` all 0); only `stale_data` survived, because `check_stale_data()` makes its own requests. Blindness, not an empty queue.

## Patch tested locally (loaders stubbed, branch file loaded in isolation)

| runs | workflows | observed |
|---|---|---|
| 0 | 0 | `::error::guardian: 0 workflow runs scanned … refusing to publish a clean report`, `rc=1`, report not written |
| 1 | 0 | `::warning::` only, `rc=0`, report written |
| 1 | 1 | `rc=0`, report written |

Early `return 1` sits before **both** report writes, so the last good report survives a blind cycle. Happy path unchanged.

## Follow-ups raised (not blockers)

1. The early return also skips `check_stale_data()` — the only subsystem that still worked on a blind cycle — so the stale-data alert and report field disappear along with the false zeros. Suggested shape: write the report with `"scan_status": "rate_limited"` **including** `stale_data`, then return 1.
2. `load_runs()` discards pages already fetched when a later page 403s, so a partial scan can report a short-but-nonzero count that this guard does not catch; log `len(runs)` against the expected ~600.

## Not done

- Did not merge #2586 (owner's branch).
- Did not touch workflow YAML or `data/*.json`.
- Did not re-verify the three owner-decision findings the PR defers (`db-sync-to-mirror` 45-min timeout, `analyst-tracker` cap vs runtime, #2576 unassigned).
