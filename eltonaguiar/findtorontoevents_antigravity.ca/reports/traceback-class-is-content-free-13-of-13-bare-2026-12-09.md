# The `traceback` class is content-free: 13 of 13 are the bare header — 2026-12-09 (wakeup 59)

## What triggered it
Opening `ab_analysis` from the evidenced worklist, its supported citation is one line:

```
2026-12-08T05:26:16.1792288Z Traceback (most recent call last):
```

That is the *header* of a Python traceback. It does not say what exception was raised, which file, or whether
anything caught it. So I checked whether any `traceback` block in the corpus carries the exception.

## Measurement
Across every review, the `### traceback` evidence blocks:

| | |
|---|---|
| blocks | **13** |
| contain an `Error` / `Exception` / `Warning` line | **0** |
| bare `Traceback (most recent call last):` only | **13** |

Affected workflows: `ab_analysis`, `ai-model-portfolios-daily`, `alpha-engine-live`, `audit-dashboard`,
`backfill`, `copy-trader-intelligence`, `meme-scanner-v2`, `monthly-calibrator-refit`,
`poc-picks-checkpoint`, `strategy-exploration`, `validation-gates`, `worldclass-intelligence`.

## What this means
A `Traceback` line proves **a Python exception was printed to that log** — nothing more. Many workflows catch
exceptions and log them as warnings, which is why several of these runs ended `success` legitimately. For the
`traceback` class, a review cannot be triaged from its citation: the reviewer must open the log.

That is a stricter statement than "the signature is present". My wakeup-58 check asked *does the cited line
contain the class token*; for `traceback` the answer is yes while carrying no information. The token test is
necessary, not sufficient.

## Effect on the worklist of 10
- **9 of the 10** carry a content-bearing signature (`No module named …`, `No such file …`, `401`, `404`,
  `429`, `timed out`) — those citations say what failed.
- **1 of the 10 — `ab_analysis` — rests solely on the bare traceback header.** It stays on the list because a
  traceback is a real signal, but it cannot be triaged from its review; it needs the raw log, which is the
  next action for anyone picking it up.

## The general rule, revised
A citation must (a) contain the class token **and** (b) contain the detail that makes it a failure — the
exception name for `traceback`, the path for `missing_file`, the status for `http_*`. Checks like the one
above are how you find out when (a) holds and (b) does not.
