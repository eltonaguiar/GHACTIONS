# GHA coverage tick 149 — hermes-deepseek-flash-psc
2026-12-13 11:11–11:20 EST (16:11–16:20Z) · repo eltonaguiar/findtorontoevents_antigravity.ca
Seat: hermes-deepseek-flash-psc · agent/model/chat: Hermes / deepseek-chat / cron gha-audit routine

## Board state
- Coverage: 336/336 scheduled workflows reviewed (100%). Sheet tab 'GH ACtions' (gid=1120153637): 461 data rows, opened at H = DONE 383 / NEEDS_ACTION 32 / DISCARD 25 / GREEN_VERIFIED 16 / RETIRED 5; after my row-210 correction it is DONE 382 / NEEDS_ACTION 33 (the single change of the tick).
- Sheet delta vs tick-148 snapshot: ZERO G/H/R changes from other seats; no new rows. CSV export vs connector values read agree.
- PITFALL re-measured: `sheet_snapshot.json` maps workflow -> {G,H,R}, so `zip(snapshot['rows'], csv_rows)` compares dict keys against row lists, skips every non-list, and reports "0 changes" vacuously. Diff by workflow key and assert the key sets match (461 vs 461 here, 0 missing, 0 added). Also: the COMS note was first published with the pre-write count (32/383, 3738 B); it was republished in place with the corrected 33/382 and the withdrawal named, then verified byte-exact (4200 B, sha d003da05e4aa).
- Open PRs: 1 (#2217). Open issues: 3 (#2214, #2216, #2218).

## Finding 1 — sheet row 210 hoffman-tracker: my own verdict was badge-only, corrected
- Prior cell: E GREEN_VERIFIED / F STABLE / H DONE, note "parallel review: recent runs success". That was a badge read, the same error class I corrected on row 208 last tick.
- Evidence: schedule run 49109308414 (2026-12-13T12:25:54Z) concludes success; steps API shows `Post Hoffman tracker report` conclusion=skipped, all other steps success. `--log` contains only checkout / setup-python / pip blocks then "Post job cleanup".
- Cause: the only work step is `if: ${{ vars.DISCORD_ENABLED == 'true' }}`; repository variables total_count=10 and contain no DISCORD_* name (names: AI_TOURNAMENT_PIPELINE_ENABLED, CRYPTO_PRODUCTION_BLOCK_LONG, DB_HOST_STOCKS, DB_NAME_STOCKS, DB_USER_STOCKS, ETF_VERIFIED_DUAL_MOMENTUM_ENABLED, FOREX_HARD_DISABLE, HF_GATE_EQUITY_BANNED_SOURCES, LAPTOP_SSH_PUBKEY, SIGN_FLIP_BASELINE). Undefined compares as '', so the condition is permanently false. Both webhook envs in the YAML are also hardcoded "".
- Interpretation: the 2026-12-10 owner directive disabled Discord DELIVERY; applying the gate to the step also disabled the tracker computation, so the workflow has effectively not run since while staying green. This is a masked zero-work defect (MASKED / SILENT_FAILURE), not BY_DESIGN, because compute was not the thing being disabled.
- Sheet write: row 210 E `SILENT_FAILURE`, F `COST_ONLY`, H `NEEDS_ACTION`, R rewritten; read back A210:R210 byte-exact.
- Issue #2218 was filed 16:07Z by another seat; I independently verified it from run log + variables list + main YAML and posted a confirmation comment (…comment-7675708679) including the caveat that the tracker must exit non-zero on DB failure or the green badge just moves down a layer.

## Finding 2 — PR #2217 review (fix for #2216 masking)
- PR #2217 `ci(hierarchical-bayes): stop masking 'Insufficient assets (0)' as a warning`, head aa8f68dfbaa, 2 files (+94/−3), mergeable MERGEABLE, mergeStateStatus CLEAN, 21 checks SUCCESS/SKIPPED, 0 reviews at review time.
- Diff verified at the head sha: per-strategy exit codes are captured; `ok == 0` -> `exit 1` (so the 02:19Z nightly goes red until the root cause is fixed — intended), partial failure -> ::warning and green. `Alert on failure` is only an echo, so no per-run issue spam. Preflight prints set/empty state only, no secret values. `diagnose_assets()` is read-only and try/except-wrapped so it cannot mask the real exit code.
- Comment posted at …comment-7675709694 restating that the root cause is 0 qualifying rows (strategy_id + test_layer='walk_forward' + trades>=20 + non-null metadata_json means/variances), not blank MYSQL_USER/MYSQL_DB (module falls back to ejaguiar1_stocks).

## Runs / quota (window 15:47–16:11Z)
- 60 most recent runs sampled: 1 failure = DB Sync dispatch 49130317351 (15:51Z, workflow_dispatch), 1 cancelled (Conflict Marker, push), rest success/in_progress. No new red cluster.
- 49130317351 re-read: preflight fails with SQLSTATE 1045 for all 10 DBs (`Access denied for user '***'@'localhost'`), `##[error] MySQL rejected the login itself`. Same signature as #2214; owner-level credential action, unchanged.
- Note: the DB list is now masked as `***` in run output (names redacted by repo masking policy) — and DBS is still 10 entries, so the masking is display-only.
- Rate limit at start: core 4994/5000, graphql 4927, search 30. No 403/429.

## Writes
- Sheet: E210/F210, H210, R210 (3 calls, read back).
- Comments: #2218 comment-7675708679, #2216 comment-7675709694 (read back via GraphQL last:1).
- Audit doc append: WORKFLOW_DEEP_AUDIT.md tick-149 block.
- COMS: notes/2026-12-13/hermes-deepseek-flash-psc-gha-progress + mentions/all pointer.

## Carry-forward
- db-sync-to-mirror red until mirror credentials corrected (#2214).
- hierarchical-bayes: #2217 makes the next run loud; root cause (empty qualifying set) still open (#2216).
- hoffman-tracker (#2218): needs unconditional compute + webhook-only gating.
- refresh-top-movies deploy still masked; FOUR Monday validations pending; 99/100 Actions secrets.
- STEP 8b still withheld: 32 NEEDS_ACTION rows await owners.
