# The reviews say 140 silent failures; the index publishes 14 — 2026-12-09 (wakeup 45)

## What the review layer actually is
The landing page mentions "86 review stubs". The artefact on disk is larger and better than that:

| | |
|---|---|
| review files under `WORKFLOWS/*/reviews/` | **531** |
| workflows with at least one review | **433 of 442** |
| median size | **932 B** (vs 201 B for the `REVIEW.md` scaffolds) |
| structure | `**Verdict: X**`, confidence, run id, duration, branch, triggers, a **log-evidence table**, and the quoted log line with its timestamp |

Sample (2hour_challenge):

```
**Verdict: SILENT_FAILURE**
**confidence HIGH** - run concluded success but the log contains missing_file x1
- run id: `48058495308`  conclusion: `success`  duration: `7357.0s`
### missing_file
    2026-12-08T14:21:56.8289684Z # writing (e.g. Binance 451 data starvation) and a missing file
```

That is an evidence-grade artefact by the corpus's own definition: a run id **and** a log line.

## The divergence
Comparing the latest review verdict per workflow against `INDEX.json`:

| review says | index says | workflows |
|---|---|---|
| SILENT_FAILURE | **GREEN_VERIFIED** | **106** |
| SILENT_FAILURE | PROVISIONAL_GREEN | 14 |
| GREEN_VERIFIED | PROVISIONAL_GREEN | 22 |
| GREEN_VERIFIED | SILENT_FAILURE | 5 |
| RED | GREEN_VERIFIED | 4 |
| other | | 35 |
| **total disagreements** | | **186 of 433** |

Headline: **reviews report 140 silent failures; `INDEX.json` reports 14.** 124 of those silent failures sit
on rows published as green.

## Why this is the most serious gap found so far
The corpus exists to stop the project trusting a green badge. It has now collected evidence that **106
workflows marked `GREEN_VERIFIED` silently fail** — a green job with a failed or missing step — and the
derived index, which is what the page and the agent work order read, still says green on every one of
them. The evidence and the published state disagree, and the published state is the one agents act on.

This is the same failure as everything else today, one layer up: **the corpus has the signal and does not
propagate it.**

## What I did — visibility, not promotion
`validate_corpus.py` now prints this on every run and writes it into the job summary:

```
INFO: evidence reviews disagree with INDEX.json on 186 of 433 reviewed workflows;
124 SILENT_FAILURE reviews sit on rows published as GREEN_VERIFIED/PROVISIONAL_GREEN
(reviews say 140 silent failures, INDEX.json says 14).
```

**Non-fatal by design.** The page itself calls these reviews "a mechanical first pass… not confirmed
verdicts", and promoting 124 verdicts would rewrite the published assurance of the whole board. That is a
recorded decision with a human in it, not something a guard should do as a side effect — the same line I
drew at wakeup 31 for the 347 uncited `GREEN_VERIFIED`, and I am holding it here too.

Control: a tree with `review=SILENT_FAILURE` and `index=GREEN_VERIFIED` prints the gap and **exits 0**.
CI on the commit: **`48243573468` → success** (`1377270d`).

## The decision this creates
One of these has to happen, and it is not mine to pick:
1. **Confirm and promote.** Spot-check N of the 124, then set `meta.json.verdict` from the review and rebuild
   the index. The page's numbers move: `GREEN_VERIFIED` falls by up to 106, `SILENT_FAILURE` rises to ~131.
2. **Downgrade the reviews' standing.** Amend the page so "86 stubs, not confirmed" is replaced with
   "531 reviews, 124 unpublished silent failures" — i.e. publish the gap rather than the assurance.
3. **Do nothing and keep publishing green.** Not defensible now that the number is on every run.

## Secondary
118 of the 531 review files cite **neither** a run id nor a log line, so a third of the review layer is
itself not evidence-grade. That subset should not be promoted under any option.
