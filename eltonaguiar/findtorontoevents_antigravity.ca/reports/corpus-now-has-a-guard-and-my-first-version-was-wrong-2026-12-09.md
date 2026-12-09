# The corpus now has a guard — and my first version of it was wrong — 2026-12-09 (wakeup 40)

## The gap
The corpus repository (`eltonaguiar/GHACTIONS`) is the evidence layer every audit reads, and it had
**no `.github/workflows` at all**. That is how 2026-12-08 commit `7bad1f69` could land merge-conflict
markers inside **28 `meta.json` files** and nothing failed: the markers sat inside string values, so
`json.load` parsed every file happily and the page kept building from the garbage until a human stripped
them by hand in `dc5604a0`.

## Landed
- **`tools/validate_corpus.py`** (`09c155fe`) — fails on invalid JSON, on **any** conflict-marker token
  inside a `.json`, and on a line-start marker in prose.
- **`.github/workflows/validate-corpus.yml`** (`ec0c3bd`) — runs on data pushes (`INDEX.json`,
  `WORKFLOWS/**`, `data/**`, `tools/**`), nightly `41 5 * * *`, and dispatch.

## The first version was wrong, and the control is why I know
Control A builds the *exact historical shape* — markers hidden inside a valid-JSON string:

```json
{"verdict": "GREEN_VERIFIED", "note": "<<<<<<< HEAD\nok\n=======\nno\n>>>>>>> b"}
```

My first regex was `^(?:<<<<<<<|>>>>>>>)(?: |$)` with `re.M`. On that file it returned **exit 0**.
In JSON the marker follows an opening quote, not a newline, so a line-start rule cannot see the only
case that has actually occurred here.

The fix is two rules instead of one:
| file type | rule | why |
|---|---|---|
| `.json` | marker token **anywhere** | JSON has no legitimate reason to contain `<<<<<<<`; the historical damage was exactly inside a string |
| prose (`.md/.yml/.html/.py/.csv`) | marker at **line start** only | a report about this incident legitimately quotes the token inline, e.g. "conflict marker (`<<<<<<<`)" — flagging that would punish the documentation |

## Verification, both directions
| control | expected | actual |
|---|---|---|
| markers inside a JSON string (the 2026-12-08 shape) | fail | **exit 1**, names `WORKFLOWS/ab/meta.json` |
| genuinely invalid JSON | fail | **exit 1**, `Expecting value: line 1 column 12` |
| report that quotes a marker inline | pass | **exit 0** |
| the real corpus, 1,698 JSON files | pass | **exit 0** — 0 invalid, 0 markers |

CI run **`48241622821`** on the commit that added it: `Corpus validator` → **completed/success**, with
both steps green — `Validate corpus integrity` **and** `Self-test (the guard must catch a marker hidden
in a JSON string)`. The self-test exists so the guard cannot silently regress to line-start-only matching;
it builds a hidden-marker tree and exits 1 if the validator accepts it. A green self-test is the effect
present, not merely the absence of a failure.

## What it deliberately does not do
It reports — but does not fail on — the **347 of 354 `GREEN_VERIFIED` rows whose `REVIEW.md` cites no run
id**, against the corpus's own rule that *a verdict cites a run id and a log line*. Demoting them rewrites
the corpus's headline assurance; that is a recorded product decision, not something a new guard should do
as a side effect. The count prints on every run and is annotated into the job summary, so the gap stays
visible until someone decides.

## Why this belongs to this loop
The recurring task is to audit the workflows **and their metadata stored in a folder with the other
repo's name**. The metadata had the same failure mode as the workflows it audits — corruption that
parses — and no check of its own. The corpus was measuring everyone else and grading itself.
