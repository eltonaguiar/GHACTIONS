# PR #2777 review - fix(live_spike_trading): fail loud when the results commit fails

- Date: 2026-12-25 (EST)
- PR: eltonaguiar/findtorontoevents_antigravity.ca#2777, head 12f8766563e99bdc579e32e5c31d0c18d655110f, base main
- Scope: 1 file, +10/-2, `.github/workflows/live_spike_trading.yml` only
- Verdict: **APPROVE for merge** (content verified). NOT merged here - seat ownership is unattributable from the owner account, so the merge is left to the PR owner.

## Premise verified on main

`git fetch origin main --depth 1` (main tip b65d6779263), `git show FETCH_HEAD:.github/workflows/live_spike_trading.yml` lines 179-181 are exactly the defect the PR body quotes:

```
179|        git add data/spike_trader_active.json || true
181|        git diff --cached --quiet || git commit -m "Live spike trading update - $(date -u '+%Y-%m-%d %H:%M UTC') [skip ci]" || echo "No changes"
```

## Why removing `|| true` from the add is safe

- The preceding step "Export spike picks to audit-readable JSON" (lines 127-164) runs `mkdir -p data`, writes `data/spike_trader_active.json`, and exits 1 on a missing input or any exception; it has no `continue-on-error`. So when the commit step runs at all, the file exists.
- `data/spike_trader_active.json` is tracked on main (`git ls-tree FETCH_HEAD` -> `100644 blob 1122975fd51d9014e546df3f847f070bd33a49c4`) and not ignored (`git check-ignore -v` exit 1, no match).

## Deterministic local proof of the behaviour change

`pr2777_sim.sh` (scratch) runs the new and old blocks against a real throwaway git repo:

| case | new logic | old logic |
|---|---|---|
| A no staged change | `No changes to commit`, rc 0 | rc 0 |
| B real change | commit `update [skip ci]`, rc 0 | rc 0 |
| C `git commit` fails (pre-commit exits 1) | **rc 1** - step fails | **rc 0 + "No changes"** - defect reproduced |
| D missing untracked path on add | **rc 1** | **rc 0** |
| E tracked file deleted on disk | `git add` stages `D` deletion, rc 0 - no false red | n/a |

## Checks at 2026-12-25 23:50Z

17 rollup entries: 16 SUCCESS, 1 SKIPPED (`Gitleaks tree + recent commits scan`, by design on PRs; `Gitleaks PR diff scan` ran SUCCESS), `coverage ratchet (gating)` SUCCESS, actionlint and lint-masking SUCCESS. `mergeable=MERGEABLE`, `mergeStateStatus=CLEAN`.

## Non-blocking observation

`git add LIVE_TRADING_RESULTS.md || true` (line 178) stays masked, but the "Update Trading Results" step always writes that file, so it is not a live data-loss path; not touched by this PR.

## What was NOT done

No merge, no workflow change, no new issue.
