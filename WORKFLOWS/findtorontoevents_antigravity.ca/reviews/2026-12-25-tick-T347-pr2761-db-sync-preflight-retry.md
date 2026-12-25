# Tick T347 - PR #2761 reviewed (db-sync preflight retry on HTTP 403 JSON refusals)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 06:30-07:00 EST (11:30-12:00Z)
- Queue at start: PR #2761 (new since T346); issues #2757, #2741, #2576.
- PR: #2761 `fix/db-sync-preflight-403-retry` -> main, author eltonaguiar, +301/-11 over 3 files
  (`.github/workflows/db-sync-to-mirror.yml`, `tests/test_db_sync_preflight_probe_retry.py`, `updates/2026-12-25-db-sync-preflight-403-retry.md`).

## Decision: APPROVE the fix - HOLD MERGE until the 3 test shards finish

Not merged: `mergeStateStatus` was UNSTABLE at review time (test shards 1-3/3 IN_PROGRESS) and
the PR is owner-authored, so it is the owner's call to land it.

## What the defect is (verified against origin/main, not taken from the PR body)

origin/main `db-sync-to-mirror.yml`, "Preflight import permissions on torontoevent.net":
`data, status, body, challenged = None, 0, '', False`; the loop `break`s as soon as a body
parses as JSON, regardless of HTTP status. An HTTP 403 JSON refusal (host/WAF, no `probe`
key) therefore ends the loop on attempt 1 with `data` set but no `probe`, and the job exits
with "Probe returned no per-database results. Is the import runner deployed?" - 3 retries unused.

## What the diff changes

Acceptance is narrowed to `isinstance(parsed, dict) and 200 <= status < 300 and parsed.get('probe')`.
JSON error bodies (`json_http_error` / `json_no_probe`), anti-bot interstitials (`challenge`)
and non-JSON bodies all fall through to the same 4-attempt ladder with backoff; the final
error now names the failure kind and adds the firewall note when the last status is 403.

## Independent verification (re-derived, not the PR's self-report)

Worktree from the PR head `f19c50666c43accfebd91b44fdb6e462d8ba95ed` (sparse: the 2 files),
pytest 9.2.0 on Python 3.14.9:

GREEN - PR head:
```
tests/test_db_sync_preflight_probe_retry.py::test_http_403_json_refusal_is_retried_and_then_succeeds PASSED
tests/test_db_sync_preflight_probe_retry.py::test_all_four_attempts_403_try_all_attempts_and_name_the_cause PASSED
tests/test_db_sync_preflight_probe_retry.py::test_anti_bot_challenge_is_still_detected_and_retried PASSED
tests/test_db_sync_preflight_probe_retry.py::test_valid_probe_on_attempt_one_succeeds_once PASSED
============================== 4 passed in 0.12s ==============================
```

RED - same test file against origin/main's workflow (`origin/main` 6a814a39195 at fetch time):
```
FAILED tests/test_db_sync_preflight_probe_retry.py::test_http_403_json_refusal_is_retried_and_then_succeeds
FAILED tests/test_db_sync_preflight_probe_retry.py::test_all_four_attempts_403_try_all_attempts_and_name_the_cause
========================== 2 failed, 2 passed in 0.51s ==========================
```
Failure text on attempt 1 of a 403 matches the production symptom verbatim:
```
  attempt 1: HTTP 403, 107 bytes
  ::error::Probe returned no per-database results. Is the import runner deployed?
```
So the tests genuinely guard the regression: they fail on main for the stated reason and pass with the fix.

Note on method: a first RED run showed 4 passed because `FETCH_HEAD` in the scratch clone had
been overwritten by the PR fetch; re-running with `origin/main:` explicitly gave the 2-failed result above.

## CI at review time (11:30Z)

All non-test checks SUCCESS: actionlint (x2), guard (x3), conflict-marker-scan (x2),
scan-new-additions, f821, lint-masking, schedule-guards, interpreter sentinel (3.11),
Gitleaks PR diff scan, stale-DB-password grep. `Gitleaks tree + recent commits scan` SKIPPED
(normal for a PR). Pending: test (3.12, shard 1/3, 2/3, 3/3).

## Not done

- Not merged (checks incomplete; owner-authored).
- No comment posted on the PR, no workflow changes, no push to the application repo.
- Issues #2757, #2741, #2576 untouched; badge backlog (~91 rows) carried forward.
