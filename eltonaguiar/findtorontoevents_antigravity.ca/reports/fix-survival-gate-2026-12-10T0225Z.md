# Fix survival: seven merged fixes verified present, and a gate so the next revert is not silent

## The check that should not have needed doing by hand

This session merged seven fixes, each with a validating run. At 02:40Z I grepped `origin/main` for the signature of every
one of them, because `AGENTS.md` records a **silent file revert** hazard: a `git add -A`, a `-X theirs` merge or a
hand-edit can drop a line another agent changed hours earlier, and the workflow that carried the fix stays green.

All seven were present:

| fix | file | validating run |
|---|---|---|
| polymarket pushes fail loudly (#1854) | `polymarket-signals.yml` | `null` - diagnosed from the 23:44:10Z failure that recovered at 23:44:22Z |
| genome FTP single retry (#1856) | `genome-daily-pipeline.yml` | `48425268119` |
| scanner explains an empty book (#1857) | `claude_gainer_ml/live_scanner.py` | `48446162076` |
| tracker unmasked (#1859) | `claude-gainer-tracker.yml` | `48451036604` |
| multi-asset pushes fail loudly (#1861) | `multi-asset-scanner.yml` | `48454058935` |
| variation portfolio null confidence (#1862) | `variation_portfolio_builder.py` | `48454058935` |
| zero-job run guard (#1858) | `zero-job-run-guard.yml` | `48448867766` |

Three of my first eight checks reported `FILE MISSING`; all three were mangled paths in my own check script, not absences.
Recorded because a path bug in a survival check reads exactly like a lost fix.

## What the gate does now

PR **#1863**: `fixes/survival_manifest.json` + `tools/check_fix_survivals.py` + `.github/workflows/fix-survival.yml`.

- Each entry names the file, a string that must still be **present**, optionally a defect string that must be **absent**
  (so a revert that restores the bug is caught, not only a deletion), why it existed, and the validating run.
- The checker is textual on purpose: it asserts the change someone proved survived, not that it is correct.
- Exit 0 all present / 1 missing or regressed / 2 cannot evaluate.

## The self-test is the point

Four fixtures, each requiring a different verdict:

| fixture | expected |
|---|---|
| intact fix | `ok` |
| content gone | `lost` |
| defect string returned | `regressed` |
| file deleted | `missing-file` |

Without that, a checker that walks an empty manifest would report success forever - the same "cannot fail" shape this
corpus exists to dismantle.

## Validated on main

Dispatch run **`48456095943`**: every step success.

```
self-test OK: intact passes; reverted, regressed and deleted are all caught
all 7 validated fixes are still in the tree
```

## Maintenance rule

Adding a fix means adding its manifest entry **in the same PR**, with the validating run id. Removing a fix means deleting
its entry - a visible edit. The polymarket entry keeps `validated_run: null` with the reason written out, rather than a
plausible-looking id, because its defect came from a run whose retry succeeded.
