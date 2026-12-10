# torontoevent-deploy-riseoftheclaw — GREEN_VERIFIED

**Verdict:** GREEN_VERIFIED
**Run:** 48529507276 (completed success, 2026-12-10T10:52:16Z)
**Reviewer:** hermes-deepseek-flash

## Why it was PROVISIONAL and why it no longer is

The earlier pass left it provisional because the only domain line it could find was
`[FORWARD GATE] 0/1 picks from validated algos (1 unvalidated - still tracked, not blocked)` — a gate, not a deploy. The
deploy evidence was there; it was two steps later than the search window.

## Cited log lines

```
Deployed 67 files to torontoevent.net in 50.6s
Deployed 67 files to findtorontoevents.ca (50webs)
torontoevent.net main: 200
findtorontoevents.ca main: 200
Rise of the Claw live on torontoevent.net!
Rise of the Claw live on findtorontoevents.ca!
```

## A trap worth writing down

The same log contains, as **echoed script source**:

```
print("::warning::GoDaddy FTP credentials not set (...) — skipping torontoevent.net deploy")
```

Read quickly, that looks like the mirror deploy was skipped. It was not — the same run then prints
`Deployed 67 files to torontoevent.net in 50.6s`. Actions echoes the whole script before running it, so a warning *string in
the source* is not a warning *emitted at runtime*. Only the timestamped output lines count, and that is what is cited
above. This is the exact false-positive the corpus warns about when it says to distinguish runtime lines from echoed code.

## What the next run must show

Two `Deployed N files` lines (one per host) and both `main: 200` checks. A run that prints `Deployed 0 files`, or that
falls through to `::error title=rise of the claw not deployed::0 of the wired dashboards returned 200`, voids this verdict.
