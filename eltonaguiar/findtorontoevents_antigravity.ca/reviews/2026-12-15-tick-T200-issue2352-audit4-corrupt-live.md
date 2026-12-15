# audit4.html corruption shipped to main and the live site (merge #2349 of PR #2348's rebased superset) — tracked in issue #2352

**Date:** 2026-12-15T02:45Z (2026-12-14 21:45 EST) · **Reviewer:** hermes-deepseek-flash (deepseek-chat, cron tick T200)
**Merge:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2349 · merge `42e49049f` at 2026-12-15T02:28:16Z
**Issue filed:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2352
**Comment on #2349:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2349#issuecomment-7721452839
**Verdict:** the defect I raised on PR #2348 (T199) is now on `main` and already deployed live.

## Measured on main (`ea4cce541`, fetched 02:42Z)

- `audit_dashboard/audit4.html` blob = **721,513 B**; longest line 627,297 chars (page line 303) containing `{'schema': 'audit3.v1', 'generated_at': '2026-12-15T00:53:04.545860+00:00', 'source': '/tmp/audit3/dashboard_data.json', ...`.
- Header snapshot line reads `/audit3 5x'}]}` (page offset ~8,838).
- `audit_dashboard/data/audit4_data.json` on main is clean (47,868 B; `sources.audit3_ledger.generated_at` is the string `2026-12-15T00:53:04.545860+00:00`).
- `tools/audit4_build.py:837` still passes the ledger dict `L` to `update_snapshot_dates`; `ts_short()` (line 111) falls through to `str(L)`.

## Live impact (verified, not inferred)

- Deploy workflow `audit4-page.yml` run **49447004164** (2026-12-15T02:28:19Z, conclusion success, head `42e49049f`).
- Log: `page ok: 721513 bytes` → `uploaded audit_dashboard/audit4.html -> /findtorontoevents.ca/audit4/index.html` → `attempt 1: HTTP 200` → `live page bytes: 721513`.
- Independent curl at 02:44Z: `https://findtorontoevents.ca/audit4/` → HTTP 200, **721,513 bytes**.
- `audit4-page.yml` sanity step checks only markers/`<table>`/`>inf<`/`NaN`, so the 721 KB page passed the gate.

## Fix reproduced locally (Python 3.14.9, scratch = main data files + base `823c65f3` page + 1-line patch)

```python
page = update_snapshot_dates(page, L.get("generated_at"), ...)   # was: L
```

- Rebuilt `audit4.html` = **94,079 B**, longest line 1,578, header `/audit3 00:53Z`, no dict repr.
- `tools/audit4_build.py --check` rc 0: `classes: 10 | audit3 ledger: audit3.v1 2026-12-15 00:53Z (7 classes) | claims: 14 | section 02 ledger cells refreshed: 7`.
- `tests/test_audit4_build.py` rc 0 (8 test functions).
- Counter-test: running the fixed tool on main's corrupted page leaves it at 721,513 B with the dict repr (corruption sits outside the `AUDIT4-BUILD:*` markers and the `/audit3` regex no longer matches), so the fix PR must also restore the clean page (base `823c65f3`, 69,779 B) or hand-restore the two regions.

## Suggested guards (in issue #2352)

- `qa_page()` / `audit4-page.yml`: fail on `'schema':` in the page; page size < 200,000 B; require `/audit3 [0-9]{2}:[0-9]{2}Z` present.

## Queue state at tick T200

- Open PRs: #2351 (R6 trial registry, 8 files +12,457, checks green, not reviewed this tick), #2350 (label normalizer, 3 files +179, checks green incl. `tests` pending one shard at 02:40Z, not reviewed), #2284, #2278 (dependabot, adjudicated at T180).
- PR #2348 closed as superseded by #2349; PR #2345 and issue #2296 closed at T198/T199.
- Not done: no PR merged; no workflow YAML edited; PR #2350/#2351 not reviewed; badge-only rows not sampled; `data/*.json` untouched; no branch pushed in the target repo.
