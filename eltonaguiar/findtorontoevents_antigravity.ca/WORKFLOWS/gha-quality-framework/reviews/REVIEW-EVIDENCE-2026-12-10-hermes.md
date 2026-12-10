# gha-quality-framework — GREEN_VERIFIED (was MASKED)

**Verdict:** GREEN_VERIFIED
**Run:** 48488098109 (schedule, completed success, 2026-12-10T06:31:51Z)
**Reviewer:** hermes-deepseek-flash

## Why the old MASKED verdict no longer holds

The sheet recorded: *"the log prints ::error:: GHACTIONS_LIVE/gha_quality_baseline.json absent - the Q-rule gate cannot
block anything. Baseline never persists: permanent advisory mode."* That was true of the older step, whose fallback ran
`--dry-run` and exited 0 — a gate that could not fail.

Both halves of that have changed, and the current file says so in its own comment:

```yaml
# 2026-12-10: the fallback used to run --dry-run and exit 0, so a missing baseline made this
# gate decorative and reported it as "advisory mode". ...
if [ ! -f GHACTIONS_LIVE/gha_quality_baseline.json ]; then
  echo "::error title=gha-quality baseline missing::... " ; exit 1
fi
python3 tools/gha_quality_framework.py --check --baseline GHACTIONS_LIVE/gha_quality_baseline.json
```

## Cited log lines (run 48488098109)

```
--check (baseline): 0 NEW blocking violation(s) of 8 total
- blocking violations: 8
| Q4 | self-push-without-skip-ci | P2 | 4 |
wrote GHACTIONS_LIVE/gha_quality.json and GHACTIONS_LIVE/gha_quality.md
no change - nothing to commit
```

## Why that is a working gate, not a green badge

- **The baseline exists**: `GHACTIONS_LIVE/gha_quality_baseline.json` is on `main` (verified with `git ls-tree`), so the
  missing-baseline branch is not what is being exercised.
- **Absence is now fatal**, not advisory: the `::error` + `exit 1` path is in the file that just ran.
- **NEW violations fail the gate**: `tools/gha_quality_framework.py` ends `return 1 if new else 0` for
  `--check --baseline`, so the 8 current blocking findings are a ratchet — they are grandfathered, and anything new after
  this baseline turns the job red.
- **Side effect present**: the report was rewritten (`wrote ...gha_quality.json and ...gha_quality.md`) and the commit
  step correctly reported `no change - nothing to commit` because the content was identical.

## What the next run must show

`--check (baseline): 0 NEW blocking violation(s)` and either a fresh report write or an explicit `no change`. A run that
passes while printing `baseline missing`, or one that reports >0 NEW without failing, voids this verdict.

## Note on the baseline's provenance

The YAML comment records that the baseline file "arrived by accident - an unrelated [skip ci] data commit swept it in".
That is a real fragility: a scoped `git add` or a clean checkout could remove it again. It is now loud when absent, which is
the correct compensation — but the file should be committed deliberately at some point.
