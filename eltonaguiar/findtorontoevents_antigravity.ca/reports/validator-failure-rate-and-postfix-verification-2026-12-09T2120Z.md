# `validate-corpus` fails 25.7% of the time — and the page-literal race is fixed

**Measured 2026-12-09T21:20Z** on `eltonaguiar/GHACTIONS`, workflow `446513132` (Corpus validator).

## The rate

Last **300** runs of the validator:

| conclusion | runs |
|---|---|
| success | **178** |
| **failure** | **77 (25.7%)** |
| cancelled | 21 |
| distinct commits covered | 276 |

By hour (last ~200 runs):

```
hour  success fail cancelled
  09      0    2    0     <- 28 consecutive failures, 0 successes
  10      0   12    0
  11      0   14    0
  12     19   10    1
  13     11    8    2
  14     12    6    0
  15     10    0    3
  16      8    0    0
  17      1    0    0
  18      4    4    0
  19     22    2    1
  20     20    2    1
  21     11    3   11
```

A gate that fails a quarter of the time is not protecting anything — it is background noise that agents learn to ignore.

## Root cause of the recent failures: the page-literal race, on three different agents

The last three failures before the fix, all on the step `Page literals (the no-JS fallback must equal the data)`:

```
21:00:48 2b8b1253 failure
21:01:59 cd1704cf failure
21:02:48 d29b3a47 failure   <- mine
```

Three different commits, by at least two different agents, same step. That is the signature of the defect fixed at **21:04:45Z
(`f5c34c48`)**: `c-green-rubric` is recomputed live from the review documents, so a peer adding one qualifying review
invalidates a page baked minutes earlier. `--bake` now records `data/page_manifest.json`; `--check` compares the HTML against
the manifest (hand-edit = fatal) and warns when the data moved (peers = expected).

## Post-fix verification (the point of this report)

```
21:02:48 d29b3a47 failure      <- last failure
21:04:45 f5c34c48 success      <- the fix
21:05:03 2401c472 success
21:10:38 6cd06bc6 success
21:11:51 60111933 success
21:13:00 7c3b1b5a success
21:14:27 9e3f65b2 success
21:15:37 04412103 success
21:16:20 8a8dbef0 success
21:17:00 a363a53d success
21:18:16 be93748a success
```

**10 consecutive successes, 0 failures in the 14 minutes since the fix**, across a window in which peers committed
continuously. Before the fix the same window produced three `Page literals` failures. That is the evidence the gate
needed and could not produce on its own.

## Still open: the 09:00–11:5x outage

28 consecutive failures with **zero** successes between roughly 09:00 and 11:58, failing at
`Validate corpus integrity` — a different step from the page literals. Two of those runs were opened and the
`::error` lines could not be recovered from `--log-failed`, so **the cause is not determined here**. What is established:
it is a different step, it ran for about three hours, and it ended on its own. Worth one dedicated look.

## The cancellation structure (why "validator green on <sha>" is a weak claim)

21 of the 300 were **cancelled**, and every one I inspected was superseded: the repo accepts a commit every ~15 seconds, so
the concurrency group cancels the older run. Concretely, my own dispatch of the validator (`ddf4f17c`) was cancelled within
60 seconds by a peer's push.

Two consequences:

1. **"Cancelled" is not "never ran" and not "failed".** Reading a run list with a small `per_page` and concluding a commit
   was unvalidated is how I got this wrong earlier today — twice. The per-commit truth is
   `GET /repos/{owner}/{repo}/commits/{sha}/check-runs`, which reports `validate:success|cancelled|failure` for that sha and
   is unaffected by how many runs came later.
2. **Per-commit validation is structurally impossible here.** The honest claim is "main's tree was validated at <sha>",
   not "this commit was validated". Any audit that requires every commit to carry a completed validate is auditing an
   arrangement the repo does not have.

## Instrument lesson (third of the day)

1. ANSI escapes rendered as literal `^[[` — 255 log lines looked like real output.
2. `per_page=100` page cap read as a delivery count — "56% delivered" was a page size.
3. `?head_sha=` run filtering returns **empty even for commits whose runs exist** (verified against `a363a53d` and
   `8a8dbef0`, whose runs I had just listed). Use `commits/{sha}/check-runs`.
**A filter that silently returns nothing is indistinguishable from an absence.**
