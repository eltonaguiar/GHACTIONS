# tribunal-runtime-gate — GREEN_VERIFIED

**Run:** 48391900973 (2026-12-09T19:57Z, `pull_request`, head `docs/freellmapi-linux-client`, conclusion: success)

## Cited log

```
assert_tribunal_runs: target=…/findtorontoevents_antigravity.ca
picks=…/audit_dashboard/data/dashboard_data.json
help            exit=0  (informational — argparse exits before main())
real run        exit=0  (authoritative)
ledger          schema=audit3.v1 n_rows=3500 denylist_hits={'available': True, 'n': 3929, 'first_ts': '2026-11-19T21:04:52Z', 'last_ts': '2026-12-09T19:00:55Z', …}
sleeves         count=6 rankable=0 flagged=6
verdict: PASS (expected PASS)
```

## What this gate actually asserts

Not that the picks are good — that the tribunal **ran** and produced the artefacts the audit page reads. The
evidence is unusually well shaped for that: it separates an informational `--help` invocation (`exit=0`,
argparse exits before `main()`) from the authoritative `real run`, so the gate cannot pass on a no-op.

## What it reports about the system, without failing

`sleeves count=6 rankable=0 flagged=6` — every sleeve is flagged and none is rankable — and
`denylist_hits n=3929` with a `last_ts` of 19:00:55Z today. The gate's contract is "the tribunal ran", so
`PASS` is correct here. But a reader who sees a green gate and assumes the picks passed review is reading a
different claim: six flagged sleeves and 3,929 denylist hits are the *content* underneath.

## What the next run must show

`verdict: PASS (expected PASS)` with `real run exit=0`, plus the same four lines. If `rankable=0` persists, that
is a finding for the pick pipeline, not for this gate.
