# `bake_page_numbers.py`: `--bake` could never clear a literal whose element had been removed

## What broke on main

`Corpus validator` failed with:

```
##[error]baked literal is stale - #c-v-action_req
```

The manifest held `c-v-action_required: "1"` while `index.html` no longer contained that element - the chip for a verdict
token that had left the vocabulary. `--check` reported `<missing>` and `--bake` could not fix it, because the bake wrote
`want` into the manifest **wholesale**, including ids with no matching element. So the gate failed on every run afterwards,
and the documented remedy ("run --bake") did not work.

## Second defect found while fixing it

`--self-test` copied `index.html` plus `data/{workflows,artifacts,reviews}.json` but **not** `data/page_manifest.json`, so
the temp tree fell back to a LIVE comparison against data files with no `INDEX.json` beside them. The "unmodified copy"
therefore failed and the self-test refused to certify anything:

```
::error::self-test: the unmodified copy already fails --check, so the test proves nothing
```

A self-test that cannot pass is not a gate.

## Fix

1. `--bake` now writes only the ids whose element exists, and prints
   `::warning title=N literal(s) dropped - no element in index.html::` naming them. Result: `108 baked`, `1 dropped`
   (`c-v-action_required`), `--check` rc 0.
2. `--self-test` copies `page_manifest.json` too, so it compares HTML against the manifest - the thing it claims to test.

## Verified

| command | before | after |
|---|---|---|
| `--bake` | wrote the unrenderable id into the manifest | `108 baked`, `1 dropped` |
| `--check` | rc 1, `<missing>` | rc 0 |
| `--self-test` | rc 1, "proves nothing" | rc 0, "clean copy passes, perturbed copy fails" |

**Rule for the gate list:** `bake_page_numbers.py --check` and `--self-test` belong in the pre-publish set. Their absence
is exactly why a stale literal reached `main`.
