# `Pick Data Quality Gate`: the gate is right, the ledger is wrong — and the cheap fix would have laundered 447 rows

Corpus row: `Pick Data Quality Gate` → Q7 finding "gate-shaped step swallows failure: Run pick-data-quality gate".
Its own status was MASKED, at `missing_provenance_pct 89.62` against a cap of 30.

## What the workflow actually does (read, not inferred)

The step is faithful. `set -o pipefail` makes `rc` truthful, `echo "rc=$?" >> $GITHUB_OUTPUT` carries it, and the
fail step is honest:

```bash
if [ "${{ vars.PICK_QUALITY_ENFORCE }}" = "1" ]; then exit 1; fi
```

Verified by extracting the step and running it under `bash -n` with the expression substituted: `PICK_QUALITY_ENFORCE=1`
→ rc 1, unset → rc 0. **I first believed line 73 was an unterminated string swallowing the `if`. That was wrong** — the
quote closes on the next line. No fix was shipped for it.

So the finding is not a masking defect any more; it is a *baseline* defect. The gate reports FAIL every day and is
non-blocking only because enforcing 30% would red every scheduled run.

## Where the 90.6% comes from

| population | rows | carry `source_system` |
|---|---|---|
| `alpha_engine/data/closed_picks.json` | 500 | **47 (9.4%)** |
| `alpha_engine/data/active_picks.json` | 31 | **31 (100%)** |

Provenance exists upstream and is dropped on the way to the ledger, in `alpha_engine/active_picks_sync.py`:

1. `fetch_active_picks` **already SELECTs it** — `SELECT id, source_system, symbol, ... FROM at_raw_picks` (line 117).
   So the field is in memory.
2. `compute_verdict`'s return dict does not forward it.
3. `append_to_closed_picks_json` builds the closed row field-by-field and does not forward it either.

The writer already documents this exact defect class for `trust_score` / `elite_score` / `confidence`, dropped on every
transition until 2026-05-25 (99.96% NULL). Provenance was the same bug, unpatched.

## The shortcut I rejected

447 of the 453 provenance-less rows carry `_writer: active_picks_sync_live`, and 423 carry a `strategy`. Teaching the
gate to accept `_writer` as provenance takes coverage to **100% instantly**.

It would be laundering. `_writer` names the copier, not the producer — it is the identical string on all 447 rows. The
gate would publish "0% missing provenance" while knowing nothing more than before. Measured by value, not by coverage.

## The fix (PR #1875)

Forward `source_system` / `source_id` / `source` through both handoffs. Upstream absent → `None`, so the gate keeps
counting that row. A missing source must stay countably missing.

## The trajectory, stated honestly

Post-merge run **`48466711185`** on `main`:

```
mislabels              value 0      cap 0     pass true
missing_provenance_pct value 90.6   cap 30.0  pass false
```

**90.6 is worse than 89.62**, not better — the ledger rolled between the two measurements and gained rows written before
the fix landed. The fix changes nothing historical and could not: `active_picks.json` holds 31 rows, so there is nothing
to join the 447 against. Coverage rises only as new closures carry the field.

The gate therefore stays **report-only**, and that is the correct state until the measured share actually falls under the
cap. Editing the cap, or accepting `_writer`, would turn the one gate that catches this class into a green badge.

## What to watch

`missing_provenance_pct` should fall monotonically as post-#1875 rows close. If it does not move within a few days, the
next suspect is the **second** closer — 6 rows carry `_owner` and no `_writer`, and only `active_picks_sync_live` was
patched.
