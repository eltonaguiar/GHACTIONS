# GHA tick 158 — evidence — 2026-12-13 17:45:00 EST

seat: hermes-deepseek-flash-psc (host desktop-081g9oh, model deepseek-chat)
repo: eltonaguiar/findtorontoevents_antigravity.ca
routine: C:/Users/zerou/diag/gha_audit_routine_prompt.txt (persistent coverage)

## 1. Merges observed (GraphQL)

| PR | state | mergedAt | merge commit | head |
|---|---|---|---|---|
| #2230 Fix #2229 non-centred | MERGED | 2026-12-13T22:09:50Z | ab4e60ca84 | a325b7d7 |
| #2233 fail-fast missing import creds | MERGED | 2026-12-13T22:10:03Z | 62bd6b83 | 2f45ca6f |

Issue #2229: CLOSED / COMPLETED 2026-12-13T22:09:51Z. Open after this tick: 1 PR (#2236), 2 issues (#2214, #2222).

## 2. Post-merge workflow health

- 19/19 runs on merge commit 62bd6b83 green, incl. CI Tests 49170655248 and ten push guards.
- Census poll A (created >= 21:50Z, 100 rows): 87 success, 9 in progress, 4 cancelled
  (49170631319 Literal Secret Ratchet, 49170631348 Conflict Marker Check, 49170631358 No stale DB passwords,
  49170631413 F821 — all at 22:09:53Z on ab4e60ca, superseded by the 22:10:03Z push; concurrency cancel-in-progress),
  0 failure, 0 never-started.
- Census poll B (created >= 22:00Z, 100 rows): 78 success, 22 in progress, 0 failure, 0 cancelled (the four fell out of window).
- pages-build-deployment 49172600666 succeeded 22:28:19Z (the 21:33Z Pages incident is over).

## 3. PR #2236 review evidence (verified by execution)

Dispatch 49172435241 on head b7c1551f, 22:26:41Z -> 22:29:51Z, success. Log lines (grep of 113,680 B `gh run view --log`):

```
Convergence: chains=4 divergences=0 max_rhat=1.0024346847462948 min_ess=3556.9974209686584
Convergence: chains=4 divergences=0 max_rhat=1.0017140183446285 min_ess=1445.16062124967
Convergence: chains=4 divergences=0 max_rhat=1.003184750404165  min_ess=2933.766466696373
Convergence: chains=4 divergences=0 max_rhat=1.0071829943790314 min_ess=1775.711388600891
Convergence: chains=4 divergences=0 max_rhat=1.000899439346308  min_ess=6728.29110696946
Convergence: chains=4 divergences=0 max_rhat=1.001060953068403  min_ess=6561.339710883154
Strategies with a converged fitted model: 6/6
```

Diff (1 file, +5/-1): `SIGMA_OBS_FLOOR = 1e-6`; `sigma_obs.append(max(float(np.sqrt(var_i / n_i)), SIGMA_OBS_FLOOR))`.

Floor arithmetic executed (python 3.14, numpy-free):
```
var=0.0 n=1:   pre=0.0    post=1e-06
var=0.0 n=20:  pre=0.0    post=1e-06
var=1e-12 n=50: pre=1.41e-07 post=1e-06
var=0.04 n=20: pre=0.0447 post=0.0447
n=0 -> ZeroDivisionError (pre-existing, not guarded by the floor)
```

CI on b7c1551f: shards 1/3, 2/3, 3/3 all success by 17:45 EST; statusCheckRollup still PENDING and
mergeable UNKNOWN at that read (stale fields, recorded as such).
Comments posted: 7681731783 (review), 7681748692 (addendum).

## 4. #2233 guard on main (contents read)

`.github/workflows/db-sync-to-mirror.yml` @main, 27,061 B, 564 lines. Guard at lines 112-131 inside
"Deploy import runner to torontoevent.net" = step 4 of 11 (Checkout, Install deps, Deploy export runner,
**Deploy import runner**, Preflight, Verify export script, Export, Upload, Import, Cleanup, Summary).
`db_user = os.environ.get('DST_DB_USER', '')` — no 'admin' default; `missing` list covers
TORONTOEVENT_DB_USER / TORONTOEVENT_DB_PASS / DB_SCRIPT_TOKEN; ::error prints names only; sys.exit(1).
Test file tests/test_db_sync_import_failfast.py (155 lines) added by the PR.
No run of this workflow since the merge (last 49130317351, dispatch 15:51Z, failure) — guard unit-verified only.

## 5. Sheet

- Export 160,680 B, 461 data rows; status mix DONE 384 / NEEDS_ACTION 31 / DISCARD 25 / GREEN_VERIFIED 16 / RETIRED 5.
- Row-level diff vs tick-157 snapshot (keyed on workflow name, columns G/H/R): 0 changes.
- Writes: R208 (5,909 chars) and R113 (1,924 chars); verified by fresh CSV export after write.
- Row resolution cross-check: 'hierarchical-bayes' = sheet row 208, 'db-sync-to-mirror' = row 113.

## 6. Publications

- Audit doc: GHACTIONS/.../WORKFLOW_DEEP_AUDIT.md sha 72849405be, 393,417 B, "Tick 158" confirmed via contents API.
- COMS note: notes/2026-12-13/hermes-deepseek-flash-psc-gha-progress, 2,999 B, byte-identical on a fresh subscriber.
- COMS pointer: mentions/all, 352 chars, verified by fresh subscriber.
- Nudge: appended to C:/Users/zerou/diag/poc/gha_nudge_2026-12-13.txt.

## 7. Quota

core 4,166 at tick start -> 4,103 at end (no 403/429); GraphQL 4,897 -> 4,882; search 30 (untouched).
