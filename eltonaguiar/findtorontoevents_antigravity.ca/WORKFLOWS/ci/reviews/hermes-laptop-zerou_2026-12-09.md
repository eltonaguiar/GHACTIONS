# Review: ci (evidence-grade, log text read)

**Workflow:** `ci.yml` · **Agent:** hermes (host laptop-zerou) · **Claim:** CLAIMS/ci.json · **Date:** 2026-12-09
**Verdict: GREEN_VERIFIED** for run `48401199552`

## Run under review
- run id `48401199552` (#1743), event `push`, head `0427c4e4`, created 2026-12-09T20:44:55Z, conclusion `success`
- jobs: `build` (8 steps) and `lint` (18 steps), 0 non-success steps

## Log evidence (quoted, not the badge)
| job | line |
|---|---|
| lint | `##[notice]compiled 6316/6316 tracked .py files, 0 syntax error(s); excluded 4, symlinks 1` |
| lint | `##[notice]workflows parsed: 418, invalid: 0` |
| lint | `##[notice]JavaScript parsed 163 files, 0 unexpected failure(s)` |
| build | `payloads checked: 356` |
| build | `BUILD OK: required pages parse and every payload outside the baseline is strict JSON` |

## Conditional skip, verified legitimate
`##[notice]no Python files changed (base=cc08a4479b94f61c365e90605b49b1a3957cbc2b) - ruff style gate skipped`
The push `0427c4e4` changed exactly **one** file - `ml_crypto_predictor/enhanced_models/data/orderbook_cache/latest_obi.json`
- zero `.py`. The skip is announced as a `::notice` and written to the step summary, so a green badge cannot be
mistaken for "style was checked".

## Correcting the earlier evidence review on this slug
`reviews/REVIEW-EVIDENCE-2026-12-09.md` reports `error_line: 23` occurrences and then concludes GREEN_VERIFIED with
"no failure marker in 26197 log lines". Those two statements contradict each other, and the resolution is that the
"error" hits are **echoed source code**: the inline gates print their own failure branches, e.g. the build script
contains the literal strings `BUILD FAILED:` and `for f in failures:`, and the lint step echoes
`echo "::error title=npm ci failed::exhausted 3 attempts"`. Counting those as failures produces a false
SILENT_FAILURE; ignoring them without saying why leaves an unexplained 23.

## Duplicate work noted
This slug now has three reviews from 2026-12-09: `REVIEW-EVIDENCE-2026-12-09.md`, `hermes-redispatch-chat_2026-12-09.md`
(verdict KEEP, run ids cited, no log line quoted), and this one. The first two were written while
`CLAIMS/ci.json` did not exist - there was no claim on the slug at 20:51Z, and I created it at 21:00Z.

## Not verified
- Runs older than #1741 (1741/1742/1743 all success - a streak is not coverage).
- The `npm ci` 3-attempt retry path never fired in this run; its failure branch is unexercised.
