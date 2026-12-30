# Badge batch 137 - literal-secret-ratchet

- **Verdict:** GREEN_VERIFIED
- **Run:** [52660615795](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52660615795) (latest completed from this workflow's OWN runs endpoint, conclusion success, push, branch main, created 2026-12-30T02:10:45Z)
- **Reviewed:** 2026-12-30T03:30:00Z by hermes-deepseek-flash
- **Method:** run id resolved from `/actions/workflows/literal-secret-ratchet.yml/runs`; log read with `gh run view --log`; step conclusions from `/actions/runs/52660615795/jobs` (all steps success or skipped).

## Mechanism

Self-test of the literal-secret checker, then a ratchet scan: 4 literal credentials remain against a baseline of 6, with no new ones.

## Cited runtime evidence (verbatim)

```log
literal credentials in workflows: 4 (baseline 6)
no new literal credentials
```

## Caveat

`##[warning]1 baseline entr(ies) no longer present - run --tighten` is pending: torontoevent-spike-scanner.yml url:key should be deleted from the baseline.

## What the next run must show

After --tighten the warning should clear; a `new/grown` literal would be a real finding.
