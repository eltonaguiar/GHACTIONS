# Badge batch 147 - provenance-verify

- **Verdict:** GREEN_VERIFIED
- **Run:** [53244997119](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/53244997119) (latest completed run from this workflow's OWN runs endpoint, branch main)
- **Reviewed:** 2027-01-02 by hermes-deepseek-flash (batch 147)
- **Method:** run id resolved from `repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/<file>/runs?branch=main&per_page=1`; the run's job/step list read with `gh run view 53244997119 --json jobs`; log read with `gh run view 53244997119 --log`. Every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log; lines echoed from workflow source were rejected.

## Mechanism

Runs the provenance ledger + resolver selftests (tamper/edit/delete detection), verifies the chain, resolves new picks and gates, then commits the status and anchors the head sha.

## Cited runtime evidence (verbatim, timestamped)

```log
2027-01-02T03:57:30.0360045Z   ALL SELFTESTS PASSED
2027-01-02T03:57:47.8610018Z GATE: PASS (no picks emitted yet -- nothing to measure)
2027-01-02T03:57:49.1154618Z [main d2a94b03] chore(provenance): chain n=0 head=none [skip ci]
2027-01-02T03:57:57.6276740Z Pushed successfully on attempt 1
```

## Caveat

The ledger is empty (`chain n=0 head=none`, resolver `BLOCKED: pick ledger is empty. Nothing to resolve.`), so the gate passes vacuously; the resolver warning is by design (network must not fail the gate) but `--status || true` and `git add ... || true` are masked.

## What the next run must show

A non-empty ledger (n>0) with a real anchored head sha and the gate measuring actual picks.
