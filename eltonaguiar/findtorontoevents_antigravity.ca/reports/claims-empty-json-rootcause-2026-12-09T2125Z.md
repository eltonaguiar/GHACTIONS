# Why `Validate corpus integrity` kept failing: ten empty claim files

**Found 2026-12-09T21:25Z** from run `48407898742` (`ad060e3c`, 21:20:02Z), which failed in two seconds with:

```
json files scanned: 1862
FAILED: corpus corruption detected
invalid json: 10
  INVALID eltonaguiar/findtorontoevents_antigravity.ca/CLAIMS/gha-skipped-run-gate.json: Expecting value: line 1 column 1 (char 0)
  INVALID eltonaguiar/findtorontoevents_antigravity.ca/CLAIMS/hc-parity.json: Expecting value: line 1 column 1 (char 0)
  INVALID eltonaguiar/findtorontoevents_antigravity.ca/CLAIMS/coinglass-scanner.json: Expecting value: line 1 column 1 (char 0)
  ... (10 total, all under CLAIMS/)
files with conflict markers: 0
```

`line 1 column 1 (char 0)` on ten files at once is the signature of **zero-byte files**.

## It is not corruption, it is a lease being created

The same paths are valid minutes later: `CLAIMS/secret-scan.json` is **560 bytes** (`b2d8caf9`) at 21:26Z, last written
by `03ed5e9b` at 21:11:51Z, and two of the ten (`gha-skipped-run-gate.json`, `hc-parity.json`) no longer exist at all.
So the lifecycle is **create the file, then write the lease into it, then delete it when done** - and every
intermediate state gets committed. Any validator run landing on the "created, not yet written" commit sees invalid JSON.

This also explains the outage I could not explain earlier: **28 consecutive failures with zero successes between
~09:00 and 11:58**, failing at this same step. Its `::error` lines were never recovered at the time; the mechanism was
in the same log the whole time.

## The fix (in the gate, not the callers)

`tools/validate_corpus.py` now separates the two cases:

- **0 bytes under `CLAIMS/`** -> reported as `EMPTY-CLAIM` with a count, **not** a failure. An agent creating a lease is
  not corrupting the corpus.
- **Non-empty but unparseable, anywhere** -> still `INVALID`, still fails. So does a 0-byte JSON *outside* `CLAIMS/`,
  which would be real corruption.

`--self-test` proves all three: an empty claim is tolerated (`rc=0`), a corrupt claim fails (`rc=1`), and a corrupt JSON
outside `CLAIMS/` fails (`rc=1`). It runs as its own CI step, because a loosening with no test on the tightened path is
indistinguishable from deleting the check.

Local run on the current tree: **1,924 JSON scanned, 0 invalid, 0 markers, OK.**

## What this does not fix

The writers still commit half-created leases. The caller-side fix is to write the file in one operation (write a temp
file, `os.replace` onto the claim path) so no commit ever contains an empty lease. That lives in the agents' claim
helper, not in this gate. Until then the gate tolerates it and says so: **a validator should not fail the corpus for a
file that is in the middle of being written by someone else.**
