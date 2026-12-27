# picks-now-refresh: PR #2841 (freshness gate on commit + FTP) - reviewed, APPROVED IN SUBSTANCE

Date: 2026-12-27 05:20:00 EST - repo `eltonaguiar/findtorontoevents_antigravity.ca`
PR: #2841 `fix(gha): picks-now-refresh stops shipping a stale file the assert rejected`, head `77bb27a27471d0ecf5c621817cc6d710f2e6f2ff`, branch `fix/picks-now-gate-on-freshness`
Workflow: `.github/workflows/picks-now-refresh.yml` (schedule `27 6,12,18 * * *`), one file changed, +10/-2
Review comment: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2841#issuecomment-8117645862 (read back identical, 2,110 B)

## 1. The change

- The freshness assert gets `id: freshness`.
- `Commit + push picks_now.json` and `FTP deploy picks-now assets to production` change `if: always()` -> `if: always() && steps.freshness.outcome == 'success'`.

Before the PR (main `08ee4691a5e`, read via `git show FETCH_HEAD:.github/workflows/picks-now-refresh.yml`): assert at line 73 with no `id` and no `if:`; both shipping steps `if: always()` at lines 127 and 148.

## 2. Independent re-measurement (not taken from the PR body)

Assert exit codes, its own python extracted and run on synthetic files:

| case | exit |
|---|---|
| stale (11 h old) | **1** |
| fresh | **0** |
| empty picks | **1** |
| `generated_at` missing | **1** |
| fresh but 2 h 05 | **1** (boundary is `> 2`) |

Gate semantics: `steps.<id>.outcome` is the pre-`continue-on-error` result; the assert has no `continue-on-error`, so outcome == conclusion. failure -> SKIP, success -> RUN, skipped -> SKIP.

## 3. Runtime evidence

Run `51990274676` (schedule, started 2026-12-26 14:22:49 EST), step conclusions:

```
 9 success   Freshness assert (fail-LOUD ...)
11 failure   Save picks to MySQL tracking table
12 skipped   Refresh OHLC coverage for tracker symbols
14 success   Commit + push picks_now.json (safe_commit_push ...)
15 failure   FTP deploy picks-now assets to production
```

This is exactly the 2026-10-17 case the PR says it preserves (assert passed, a later step died, the fresh file was still pushed) - and under the new gate it still runs, because the assert's outcome is `success`.

FTP failure in that run is not a code defect:

```
2026-12-26T19:31:00.0012938Z socket.gaierror: [Errno -3] Temporary failure in name resolution
```

## 4. Caveats found in review (not in the PR body)

1. **No retained run shows the assert failing.** This workflow has 5 failure runs in the 90-day window; only `45821092522` and `51990274676` still return logs, and neither has an assert failure. The stale-shipping defect is proven by code, not by a log line - a preventive fix.
2. **Undocumented behaviour change.** The assert has no `if:`, so it is `success()`-gated. If `Generate picks`, `Merge finpredict-v4 model picks` or `Install dependencies` fails, the assert is SKIPPED -> outcome `skipped` -> the new gate skips commit + FTP, where they previously ran. Right for a stale file; but a fresh JSON written before a `merge_model_picks.py` failure would no longer be pushed. Suggested in the comment: `if: always()` on the assert step makes the gate total.

## 5. Decision

**Approve in substance. No merge** - mergeState UNSTABLE, `test (3.12, shard n/3)` IN_PROGRESS, mergeable UNKNOWN at 05:15 EST; owner's call. actionlint, guard, lint-masking, schedule-guards, Gitleaks PR diff scan, interpreter sentinel all SUCCESS on the PR.
