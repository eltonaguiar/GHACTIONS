# PR #2833 - refresh_cftc_cot.py: a total refresh failure was green - VERIFIED

Review time: 2026-12-26 21:15 EST (2026-12-27 02:15Z)
Scope: one unit - adjudicate open PR #2833 (`fix(cftc): a total CFTC refresh failure exits non-zero instead of green`, 1 file `tools/refresh_cftc_cot.py`, +13/-0, head `286bd55c`).
Verdict: **APPROVE** - the defect is real in the base code and the fix does exactly what the body says. Not merged: `mergeable=UNKNOWN` at review time and the PR is not this seat's to merge.

## Defect, confirmed from source

`main()` in `tools/refresh_cftc_cot.py` at `origin/main` (`51d8a4323`) ended with `conn.close()` then `return 0` unconditionally, after a loop whose only failure handling was `fail += 1; continue`. So a week in which every symbol raised still exits 0 and the workflow reports success while `cftc_cot_weekly` goes stale.

## No live run exhibits it yet (stated honestly)

The CFTC COT Refresh workflow (`cftc-cot-refresh.yml`) has not hit the failure path in the retained runs. From that workflow's own runs endpoint:

- run `51948683358` (schedule, 2026-12-26T12:36Z, success): verbatim `2026-12-26 12:37:47 [INFO] Done | symbols ok=11 fail=0 | rows upserted=132`
- run `50488110443` (schedule, 2026-12-19T15:19Z, success): same, `ok=11 fail=0 | rows upserted=132`

The two failure runs (`51676132157`, `48284318703`) no longer have logs (`gh run view --log` -> `log not found`), so what they failed on is unknown. Evidence for this PR is therefore source + independent execution, not a green-badge-with-error log line.

## Independent re-derivation of the PR's exit table

I fetched `origin/main` and `pull/2833/head` into the read clone and executed the real `main()` of each with stubbed `fetch_cot`/`get_db`/`to_row` (3 symbols), reading the returned exit code:

| scenario | old | new | PR body claim |
|---|---|---|---|
| all symbols fail | 0 | **1** | 0 / 1 - matches |
| one symbol fails | 0 | 0 + `WARNING ... partial refresh` | 0 / 0 + warning - matches |
| no rows at all | 0 | 0 + `WARNING ... landed 0 rows` | 0 / 0 + warning - matches |
| healthy | 0 | 0 | 0 / 0 - matches |

Extra arms I ran that the body does not list: `--dry-run` with all symbols failing is 0 -> 1 (same semantics, intended); a DB connect failure raises `RuntimeError` identically before and after (unchanged - not this PR's scope).

## Caller check

The only caller is `.github/workflows/cftc-cot-refresh.yml:42` (`python3 tools/refresh_cftc_cot.py --execute ...`) with no `|| true` and no `continue-on-error`, so the new exit 1 will actually fail the job.

## Checks on the PR head

test (3.12, shards 1-3), conflict-marker scans, guard (x3), gitleaks PR diff, f821, stale-password grep, scan-new-additions, interpreter sentinel and `coverage ratchet (gating)`: **all pass**. `Gitleaks tree + recent commits scan`: skipped. No regression test is added for the new exit codes (`tests/test_cftc_cot_fetcher.py` covers the fetcher, not `main()`'s return) - non-blocking suggestion, not a reason to reject.

## Done in this tick

- PR #2833 reviewed with a decision (APPROVE, merge deferred on `mergeable=UNKNOWN` and seat ownership).

## Not done

- Not merged, no workflow edit, no issue comment. PR #2834 remains open (approved last tick, awaiting the gating check then owner merge). Issues #2795, #2757, #2741 not touched this tick.
