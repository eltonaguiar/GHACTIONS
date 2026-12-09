# The cancelled run deployed to all three sites — and never ran its own verification — 2026-12-09 (wakeup 67)

## Correcting what I reported last cycle
I said run `48236155786` was "killed mid-FTP, which leaves /audit stale". **That was wrong.** Checked by
HTTP HEAD against every surface the workflow deploys to:

| surface | Content-Length | Last-Modified |
|---|---|---|
| `findtorontoevents.ca/audit/data/dashboard_data.json` | 29,226,956 | 2026-12-09 **06:13:24Z** |
| `torontoevent.net/...` | 29,226,956 | **06:13:28Z** |
| `tdotevent.ca/...` | 29,226,956 | **06:13:30Z** |

Identical bytes on all three, stamped within 6 seconds of the step's start — the **sequential per-target
deploy completed**. It is also a *new* payload: 29,226,956 B vs the 29,598,157 B / `generated_at
01:25:03Z` snapshot I have been reasoning from. So the site was not left stale by this run.

## The harm that is real
The job was cancelled at **07:27:36Z**, and these four steps never ran:

```
Anti-overfit GATE (blocking — fails only on regression vs the ...)   pending
Verify deploy freshness (payload generated_at, not rendered ...)     pending
Record what was deployed, where (deploy ledger)                      pending
Verify URLs                                                          pending
```

So the run shipped a payload to three live surfaces and **skipped every check of what it shipped**, including a
step whose own name says *blocking*. The verification I just did by hand — three HEADs comparing size and
timestamp — is exactly what `Verify deploy freshness` and `Verify URLs` exist to do automatically. A
cancelled run cannot be distinguished from a verified one downstream, because the deploy happened.

## Where the 74 minutes went
Step `Deploy to all 3 FTP sites (sequential, per-target verified)`:

```
started_at   2026-12-09T06:13:21Z   (job start 05:27:36Z)
uploads land 06:13:24 / 06:13:28 / 06:13:30Z
still in_progress at cancellation 07:27:36Z   ->  74.3 min in the step, ~9 s of which produced the files
```

Everything the step existed to *do* had finished 9 seconds in. The remaining 74 minutes produced nothing, and
they starved the four steps behind it. That is a `COST_DEFECT` with a mechanism: the step does not return
after its uploads complete — most plausibly the per-target re-read/verify path, but I could **not** confirm
which branch, because the log archive for the cancelled job is an **empty zip** (`PK\x05\x06`, 22 bytes):
GitHub returned no step log for it. I am not going to name a line I have not read.

## Two numbers that were wrong in my earlier reports
1. **The timeout that fired was 120 min, not the declared 115.** The file at `e8419d1b` says
   `timeout-minutes: 115`, and the job ran `05:27:36 -> 07:27:36` = **exactly 120.0 min**. GitHub's
   enforcement overran the declaration by 5 minutes. That is the concrete argument for the 145 ceiling I
   landed in `346048bf5b33`: the margin is not cosmetic, the platform uses it.
2. **The declared range in the file is also stale.** Recent job durations: 100.8 success, 107.5 success,
   85.0 failure, 120.0 cancelled, and 131.7 success in the 37-run sample. The header's "63-125 min" does not
   cover the 131.7 that succeeded.

## What this changes about my own fix
`346048bf5b33` (115 -> 145) is still correct and is now better evidenced, but it addresses the *symptom*.
The step that hung for 74 minutes after finishing its work is the defect, and raising a ceiling around it
just gives it more room to hang. The next scheduled audit-dashboard run will show whether 145 lets the
verification steps execute; if it does not, the deploy step needs a timeout of its own that fires while the
verification can still run.

## Still open
`48237612512` (regen) 111 min, `Commit updates` since 07:04:59Z. `48239164655` (audit-on-fix) also
`in_progress`. Hub still `76170434`.
