# Review: crypto-ml-edge

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 26645634876 (2026-05-29 11:18:10 EST)
**Verdict: UNVERIFIABLE_STALE (log expired, last run 2026-05-29)** · batch 92 (T397)

## Evidence

- Workflow state: `active` (`Crypto ML Edge GSD Scanner`, `.github/workflows/crypto-ml-edge.yml`).
- Latest main run 26645634876: API says `completed/success`, created 2026-05-29T15:18:10Z.
- `gh run view 26645634876 --log` -> `failed to get run log: HTTP 410: Server Error` - GitHub has expired the log, so there is no runtime evidence to quote.

## What it did

Nothing this tick: an API-level success from 7 months ago proves only that the badge was green, not what the job did. No timestamped runtime line is retrievable.

## Next run must show

A fresh main run with a readable log. Until then this row cannot be verified, and a 7-month-old run on an `active` workflow is itself worth flagging.
