# PR #2836 - smart-money-tracker: verify step fails loud - VERIFIED

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- PR: #2836 `fix(smart-money): verify step fails loud instead of swallowing errors`
- Author: eltonaguiar (owner) - reviewed, not merged (other seat's PR)
- Base/head: main <- fix/smart-money-verify-fail-loud
- Scope: 1 file, .github/workflows/smart-money-tracker.yml, +23/-16
- Reviewed: 2026-12-27 02:23:00 EST
- CI: 16 pass, 1 skipping (Gitleaks tree + recent commits scan, skipped - PR runs the diff scan instead) - all three test (3.12) shards pass.

## Claim under review
`Verify data populated` previously did `except: print('Verify: parse error')` and exited 0, so an
unreachable endpoint, a non-JSON body or an `{"ok": false, "error": ...}` payload all looked like success.
Fetch steps also swallowed parse errors with no `::warning`.

## How it was independently verified (not just read)
1. Fetched the file at head (`gh api ...?ref=fix/smart-money-verify-fail-loud`) and at `main`.
2. Extracted the inline `python3 -c` body from the verify step on both branches, unescaped it the way the
   shell would, and ran it with 5 payloads:

| payload | main rc | head rc | head output |
|---|---|---|---|
| ok + 2 ratings | 0 | 0 | AAPL: 2 rating periods, target_mean=$210 |
| ok + 0 ratings | 0 | 1 | ::error ... AAPL has no analyst ratings |
| error payload | 0 | 1 | ::error ... finnhub 429 |
| HTML body | 0 | 1 | ::error ... unreachable or unparseable |
| empty body | 0 | 1 | ::error ... unreachable or unparseable |

   The exit-code change is real: 4 of 5 payloads went from silent rc=0 to rc=1 with a `::error` annotation.
3. `except SystemExit: raise` precedes the broad `except Exception`, so the explicit `sys.exit(1)` is not
   swallowed (confirmed by the rc=1 results above).
4. YAML parses; 5 jobs as claimed. The new `Flag finnhub degraded mode` step gates on `FINNHUB_DEGRADED`,
   which IS written to `$GITHUB_ENV` earlier in the analyst step (verified occurrence in the head file), so it
   is not dead code.
5. The verify step has no `continue-on-error`, so the non-zero exit actually fails the job.

## Verdict
APPROVE code-wise. The masked-failure claim is confirmed by measurement. Not merged: owner's PR, merge is
the owner's/other seat's call.

## Not done
No merge. No issue work this tick. PR #2837 (previous tick) untouched here.
