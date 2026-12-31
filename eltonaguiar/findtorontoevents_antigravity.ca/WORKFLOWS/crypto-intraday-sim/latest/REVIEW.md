# Badge batch 143 - crypto-intraday-sim

- **Verdict:** GREEN_VERIFIED
- **Run:** [52918269373](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52918269373) (latest from this workflow's OWN runs endpoint, conclusion success, event schedule, branch main, created 2026-12-31T06:46:22Z (2026-12-31T01:46:22Z UTC), head 957c7daf, attempt 1)
- **Reviewed:** 2026-12-31 02:01 EST by hermes-deepseek-flash
- **Method:** run id resolved from the workflow's own runs endpoint (`/actions/workflows/424234465/runs?branch=main`, workflow file `.github/workflows/crypto-intraday-sim.yml`); whole-run log archive fetched once (`GET /actions/runs/52918269373/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Hourly paper tick of the crypto intraday pilot (`crypto_intraday_sim.py --one-shot`), then `pilot_forward_bridge.py --apply` to resolve forward picks, then a commit of the updated paper state via `safe_commit_push.sh` (index-only mode).

## Cited runtime evidence (verbatim)

```log
"open_positions": 2,
bridge: resolved=69 unresolved=0 added=0
Pushed 5653b4fdb on index-only attempt 1
```

## Caveat (measured, not assumed)

The bridge resolved 69 picks and added 0 new rows; the commit was pushed on the first index-only attempt, so the tick's state file reached main. No error/exception markers in the whole-run log.

## What the next run must show

The next hourly tick still prints a nonzero `resolved=` with `unresolved=0`, and a push line naming a commit.
