# badge-only batch T178 — 2026-12-14T09:35Z (2026-12-14 08:35 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: the next 8 scheduled rows in the weakest remaining class — `verdict_note == 'parallel review:
recent runs success'` and no `last_verified_run_id` (146 rows in that exact class in `data/workflows.json`).
They are the first 8 alphabetically after `copytrader-tracker`, which batch S (2026-12-14T03:45Z) closed.
Next cursor after this batch: `dynamic-universe`.

Every run id was resolved from that workflow's own
`/actions/workflows/{file}/runs?branch=main&event=schedule` endpoint (none borrowed); every cited line was
re-checked as an exact substring of that run's own log after ANSI stripping, with executor echoes
(`[command]`, `echo`, `print(` source, YAML bodies) rejected before framing.

| slug | workflow id / state | run | created | verdict | cited line (runtime) |
|---|---|---|---|---|---|
| deploy-movieshows-all | 283086398 / disabled_manually | none (0 schedule runs) | — | DISABLED | no run exists; `state=disabled_manually`, total schedule runs 0 |
| deploy-movieshows2 | 431332606 / disabled_manually | none (0 schedule runs) | — | DISABLED | no run exists; `state=disabled_manually`, total schedule runs 0 |
| deploy-movieshows3-hotfix | 283086400 / disabled_manually | none (0 schedule runs) | — | DISABLED | no run exists; `state=disabled_manually`, total schedule runs 0 |
| **deploy-vetted-picks** | 281989494 / active | 49290891373 | 2026-12-14T12:54:19Z | **SILENT_FAILURE** | `2026-12-14T12:57:42.6027494Z Vetted: 0, Rejected: 45` |
| dispatch-registry-changed | 445131902 / active | 48157061140 (push) | 2026-12-08T20:43:43Z | NOT_SCHEDULED | triggers are `push` on `docs/strategy_hub/kyt_preregistrations.json` only; 0 schedule runs |
| dna-mutation-cycle | 282205669 / active | 49218922465 | 2026-12-14T05:22:34Z | GREEN_VERIFIED | `2026-12-14T05:23:10.1441709Z [DNA] Generated 40 new mutations (4185 total active)` |
| **dna_strategy_pipeline** | 281988695 / active | 49288483441 | 2026-12-14T12:40:52Z | **SILENT_FAILURE** | `2026-12-14T12:43:22.2262034Z 2026-12-14 12:43:22,225 - GeneratePicks - INFO - Generated 0 picks, written to genome/active_picks.json` |
| dxy-state-update | 282205670 / active | 48797056956 | 2026-12-11T13:56:29Z | GREEN_VERIFIED | `2026-12-11T13:58:11.7722600Z [dxy-state-updater] DXY=105.252 SMA20=104.334 5d=+0.34% → trend=NEUTRAL` |

## The two false greens

**deploy-vetted-picks — green every 4h, vets 0 of 45, commits nothing.**
Run 49290891373 (schedule, attempt 1, conclusion success, 12:54:19Z→12:57:46Z). Runtime lines:

```
2026-12-14T12:56:21.2308348Z INFO:__main__:Loaded 0 picks from genome system
2026-12-14T12:56:21.2313390Z INFO:__main__:Loaded 45 picks from consensus
2026-12-14T12:57:42.6027494Z Vetted: 0, Rejected: 45
2026-12-14T12:57:42.6027849Z WARNING:__main__:No picks passed vetting!
2026-12-14T12:57:42.6671246Z No changes to commit
```

Same 0-vetted result in the three prior runs I checked: 49248188895 `Vetted: 0, Rejected: 29`
(08:53:50Z), 49215430125 `Vetted: 0, Rejected: 39` (04:57:27Z), 49290891373 `Vetted: 0, Rejected: 45`.
Score distribution in the 12:54 run: 25×37, 0×2, 40×2, 55×2, 60×1, 65×1 — nothing reaches the 70
threshold (`is_vetted = score >= 70 and price_valid`, `signal_aggregator/deploy_vetted_picks.py:224`).
Reason counts across the 45 rejections: `No forward test data` 45, `Low consensus: only 1 system(s)` 44,
`Quality too low: 0.0` 42. Cause of the zero genome side: `Loaded 0 picks from genome system` because
`genome/active_picks.json` is empty — produced by dna_strategy_pipeline below.

**dna_strategy_pipeline — green every 4h, generates 0 picks from 13,715 candidates.**
Run 49288483441 (schedule, attempt 1, conclusion success, 12:40:52Z). Runtime lines:

```
2026-12-14T12:43:03.3541152Z 2026-12-14 12:43:03,353 - GeneratePicks - INFO - Current regime: trending_up
2026-12-14T12:43:03.3582556Z 2026-12-14 12:43:03,358 - GeneratePicks - INFO - Symbol BTC: 0 specialized, 230 general
2026-12-14T12:43:03.9248713Z 2026-12-14 12:43:03,924 - GeneratePicks - INFO - Generated 13715 total candidates
2026-12-14T12:43:22.2262034Z 2026-12-14 12:43:22,225 - GeneratePicks - INFO - Generated 0 picks, written to genome/active_picks.json
2026-12-14T12:43:22.2332722Z Successfully generated 0 picks
2026-12-14T12:43:40.1282037Z Pushed successfully on attempt 1
```

Same result in the two prior runs (49245957131: 13,720 candidates → 0 picks; 49213869301: 13,721 → 0).

Root cause, re-derived from the tree at run head `3c9219c26b69d80ccf8bf04f369273caf7c722ef` and the
committed SQLite file `battleground/data/dna_factory.db`:

1. `dna_strategy_pipeline.yml:165-176` always calls `genome/generate_picks.py ... --tier-filter`.
2. With `--tier-filter`, `generate_picks.py:416-419` keeps only strategies where
   `should_emit_pick(_get_strategy_tier(id))` is true (`EMIT_TIERS = {SANDBOX, FRESH_PICKS, DNA_MASTER}`, line 41).
3. `_get_strategy_tier()` (lines 49-64) runs `SELECT current_tier FROM strategy_tiers WHERE strategy_id = ?`
   against `battleground/data/dna_factory.db` and swallows every exception as `"UNKNOWN"`.
   That DB has tables `factory_strategies`, `factory_trades`, `sqlite_sequence` — **there is no
   `strategy_tiers` table** (local sqlite3 open of the committed blob: `select name from sqlite_master`
   returns those three only). So every strategy resolves `"UNKNOWN"` → every scored list becomes empty → 0 picks.
4. Even with the table name corrected the gate still blocks: the real table is
   `factory_strategies(…, tier, …)` and all 176 rows are `INCUBATOR` (not an EMIT_TIER); and the catalog
   ids (`SCALP`, `cot_positioning`, …) are names, not the factory's 32-hex `strategy_id`s.

Downstream consequence: `deploy-vetted-picks` `Loaded 0 picks from genome system` every run, and the
genome half of the vetted-picks pipeline is permanently empty. Both workflows stay green because
`generate_picks.py` exits 0 on 0 picks and `deploy_vetted_picks.py` returns early on `not vetted`.

## GREEN_VERIFIED rows (supporting lines)

- dna-mutation-cycle, 49218922465 (05:22:34Z):
  `2026-12-14T05:23:10.1441709Z [DNA] Generated 40 new mutations (4185 total active)` and
  `2026-12-14T05:23:19.8378849Z Pushed successfully on attempt 1`.
- dxy-state-update, 48797056956 (2026-12-11T13:56:29Z, weekday cron 13:54Z — Friday's run is the latest;
  today's 2026-12-14 run has not fired at review time):
  `2026-12-11T13:58:11.7722600Z [dxy-state-updater] DXY=105.252 SMA20=104.334 5d=+0.34% → trend=NEUTRAL`,
  `2026-12-11T13:58:11.7723682Z [dxy-state-updater] Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/dxy_state.json`,
  `2026-12-11T13:58:19.1208286Z Pushed successfully on attempt 1`,
  `2026-12-11T13:58:19.9837352Z Artifact dxy-state-151 has been successfully uploaded! Final size is 374 bytes. Artifact ID is 16528293579`.

## Non-scheduled / disabled rows

- `deploy-movieshows-all` (283086398), `deploy-movieshows2` (431332606), `deploy-movieshows3-hotfix`
  (283086400): `/actions/workflows/{id}` state `disabled_manually`; own runs endpoint with `event=schedule`
  returns `total_count: 0`. Nothing to verify — not a badge-green.
- `dispatch-registry-changed` (445131902): YAML has `on: push: branches: [main] paths:
  docs/strategy_hub/kyt_preregistrations.json` only — no `schedule` block. 3 runs total, all `push`,
  all success, last 48157061140 at 2026-12-08T20:43:43Z. Event-driven, not a scheduled row.

## Verification

8/8 rows resolved from their own workflow id/runs endpoint; 4 logs downloaded and scanned
(deploy-vetted-picks 797 lines, dna-mutation-cycle 382, dna_strategy_pipeline 3777, dxy-state-update 450);
zero `##[error]` / `Traceback` lines in all four; every cited line asserted as an exact substring of the
raw ANSI-stripped log. Disabled/not-scheduled rows verified from `/actions/workflows` state + own runs totals.

## Not covered by this batch

Next cursor: `dynamic-universe` (145 rows left in the exact class). No PR opened for the tier-gate defect;
filed as an issue with the measured numbers (see this tick's issue). Did not touch open PRs
(#2291 reviewed by a peer, #2284/#2278 dependabot already rejected at tick 180) or issues
#2214/#2264/#2289/#2290/#2256.
