# secret-scan — GREEN_VERIFIED

**Run:** 48391901028 (2026-12-09T19:57Z, `pull_request`, head `docs/freellmapi-linux-client`, conclusion: success)

## Cited log

```
Artifact gitleaks-results.sarif.zip successfully finalized. Artifact ID 16329802167
✅ No leaks detected
```

and from the push run 48264812672 on `main`:

```
HEAD tree baseline scan: 365 finding(s) across 78 file(s)
Recent git commits scan: 0 finding(s) across 0 file(s)
```

## What the green means, precisely

The scan is **baselined**: 365 known findings across 78 files are tolerated, and a run fails only on *new*
findings. The PR run says no leaks were introduced. That is a working gate — it compares against the recorded
baseline rather than pretending the tree is clean.

## Caveat worth keeping

365 findings across 78 files is a large accepted surface. "No leaks detected" describes the delta, not the
repository. A reader who takes it as "the repo is clean" would be wrong, and the two lines above sit in
different runs, so the page should never be quoted without the baseline number beside it.

## What the next run must show

`✅ No leaks detected` **and** a baseline count that is not growing. A baseline that climbs silently turns
this gate into a formality.
