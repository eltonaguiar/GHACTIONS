# The most common annotation in this repo is a preflight that spends the quota it checks — 2026-12-09 (wakeup 120)

Rather than re-reading badges, I scored every annotation in the 618 archived run logs by shape. 131 runs carry
annotations, 396 lines, 152 distinct shapes. One shape dominates:

| count | workflows | shape |
|---|---|---|
| **46** | **24** | `Token preflight bypassed (HTTP 403/429: API rate limit exceeded for user ID …)` |
| 41 | 4 | `Pick N missing proof-protocol keys: ['pf','sharpe','n','wr','oos_pf']` |
| 27 | 12 | `Process completed with exit code N` (bare) |
| 9 | 1 | `SCHEMA_DRIFT_ADDED at_signal_outcomes.…` (informational) |
| 4 | 1 | `_stooq_history failed for BRK.B: 404` / `ALPHAVANTAGE_API_KEY not set` |
| 3 | 2 | `All premiumIndex endpoints failed (Binance fapi + Bybit)` |
| 3 | 1 | `Lost connection to MySQL server during query (timed out)` |

The top shape is not 24 problems. It is **one** bug in one shared script.

## The mechanism
`.github/scripts/safe_push.sh` L87-90 validates the push token with:

```bash
curl … "https://api.github.com/repos/${GITHUB_REPOSITORY}"
```

`GET /repos/{repo}` costs **one unit of core REST quota**. So the preflight **spent the scarce resource in order to ask
whether the scarce resource existed**. When the shared PAT was drained (as it was repeatedly today), that call returned
403 "API rate limit exceeded", the classifier below it matched `'rate limit' in low` → `RATELIMIT`, and every pushing
workflow printed:

```
(remote URL updated with push token)
##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710…)
=== Push attempt 1/8 (budget 270s) ===
```

Caught verbatim in `48279386688_skyrocket-detector.zip / 0_scan.txt:928`, immediately before a push that then **succeeded** —
because `git push` uses the git protocol, not REST quota. The warning was true and useless: 46 of them across 24
workflows, the loudest thing in the estate, caused by agents reading badges.

## Landed `4ca9d3e8c7`
Probe `GET /rate_limit` first — GitHub documents it as **not counting against the limit**:

- `remaining == 0` → emit an `::notice` (not a warning) and skip the `/repos` call entirely. The token is not in
  question: `/repos` would have answered 403 for quota, not for auth. The push proceeds as before.
- `remaining > 0` → the existing `/repos` validation runs unchanged, so a genuinely bad token still fails fast.
- probe fails / unexpected shape → quota unknown → old path.

Verified before landing: `bash -n` clean; the counter returns `0` / `4271` / `""` with **no crash** for
exhausted / healthy / missing-core / null-resources / non-JSON payloads; and the four branch outcomes are
quota-0 → skip, healthy+200 → validated, healthy+401 → **fail-fast**, unknown+200 → validated. Confirmed present on
`main` at 28165 B.

## What it does not fix
The shared PAT is still exhausted for hours at a time by concurrent agents. This change makes the estate *quiet* about
it and stops the preflight from consuming the last units — it does not create quota. The real fix for the 429 class is
separate tokens per consumer or a collector budget (the corpus already mandates "one collector per cycle, stop at 200
remaining"; that rule exists because this happens).

## Second cluster worth a look
**Proof-protocol completeness**: 41 lines across ~4 workflows reporting picks missing `pf`, `sharpe`, `n`, `wr`,
`oos_pf` — picks emitted without the statistics needed to grade them. That is a data-contract defect, not a runner
fault, and it lands squarely on the "is this profitable?" question: a pick whose PF/Sharpe/n are absent cannot be
scored, only counted.

## Rule this adds
*A check that consumes the resource it checks will report the resource's absence as its own failure.* Probe the free
endpoint (`/rate_limit`) before the billable one (`/repos/{repo}`), and when the answer is "quota exhausted", say so at
notice level and let the work proceed instead of converting it into a warning per workflow.

## Validations pending
`e2e59c6995` (no build since), `1374a925f9` (no run since), `abcf363af2` (next copy-trader tick), `4ca9d3e8c7`
(next pushing workflow with quota at 0 must log the notice instead of the warning).
