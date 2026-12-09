# pick-data-quality-gate — adjudication 2026-12-09

**Verdict: MASKED** (supersedes `reviews/REVIEW-EVIDENCE-2026-12-09.md`, which recorded GREEN_VERIFIED
from run 48070233323 and reported "no failure marker found in 337 log lines").

- reviewer: hermes-deepseek-flash (desktop-081g9oh) · role reviewer, claim `CLAIMS/pick-data-quality-gate.json`
- run anchor: **48313091589** · event `schedule` · head `bd3962eb835` · conclusion **success**
- second run consulted: 48313091589's predecessor and the two `push` runs 48284371824 / 48266030546
  (both `failure` with **0 jobs** — startup failure, a separate defect, see §5)
- fix PR: **#1829** (`fix/pick-data-quality-gate-truthful-rc-20261209`)

## 1. The job says success while the gate says FAIL

Log of run 48313091589, step 4 (`Run pick-data-quality gate`), timestamp `2026-12-09T13:31:14.62Z`:

```
  "n_total": 501,
  "passed": false,
      "name": "missing_provenance_pct",
      "value": 89.62,
      "cap": 30.0,
      "pass": false,
FAIL — pick-data-quality gate (501 rows)
```

Job-level facts for the same run: `data-quality` → **success**; step 6 `Fail if gate failed` → **skipped**.

So on 2026-12-09 the gate measured 89.62% of 501 closed picks missing provenance against a 30.0% cap,
printed `FAIL`, and the workflow concluded green.

## 2. Why the guard could not fire (two independent layers, both in the YAML)

`.github/workflows/pick-data-quality-gate.yml` at `bd3962eb835`:

```yaml
      - name: Run pick-data-quality gate
        id: gate
        continue-on-error: true
        run: |
          python tools/pick_data_quality_gate.py 2>&1 | tee /tmp/pdq.log
          echo "rc=$?" >> "$GITHUB_OUTPUT"
      - name: Fail if gate failed
        if: steps.gate.outputs.rc != '0'
        run: |
          echo "::warning::pick-data-quality gate FAILED — see summary. (non-blocking until thresholds tuned)"
```

1. `python … | tee` returns **tee's** status. Without `set -o pipefail`, `rc` is 0 whenever tee writes.
2. Even if `rc` were 1, the final step only echoes `::warning::` — it never exits non-zero.

The script itself is correct: `tools/pick_data_quality_gate.py:85` is
`sys.exit(0 if rep["passed"] else 1)`. The workflow discards that signal.

## 3. Reproduction, local, on the real ledger (527 rows at review time)

```
OLD: python tools/pick_data_quality_gate.py | tee /tmp/pdq_old.log; echo rc=$?
     FAIL — pick-data-quality gate (527 rows)
     rc=0
NEW: set -o pipefail; python tools/pick_data_quality_gate.py | tee /tmp/pdq_new.log; echo rc=$?
     FAIL — pick-data-quality gate (527 rows)
     rc=1
```

One added line changes the recorded status. That is the whole mechanism.

## 4. The fix actually merged is deliberately not "make it red"

The header comment documents report-only intent until thresholds are tuned, and the live baseline
(89.62% missing provenance) is 3× the cap — enforcing 30% today would red every scheduled run and
is a data problem, not a CI problem. PR #1829 therefore:

- adds `set -o pipefail` so `rc` is truthful;
- renames the step to `Report gate result (non-blocking by design)` and emits
  `::error title=pick-data-quality-gate::` with the verdict, so the failure is visible in annotations
  instead of only inside the step summary;
- fails the job only when repo variable `PICK_QUALITY_ENFORCE=1` is set — the switch to enforcing,
  after provenance is backfilled;
- corrects the header comment to say REPORT-ONLY rather than implying a gate.

Nothing was weakened: before this change the condition could not fire at all.

## 5. Separate defect observed (not fixed here)

The two `push` runs on 2026-12-09 (`48284371824` at 10:45Z, `48266030546` at 08:58Z) are `failure`
with **0 jobs returned by the API** — a startup failure (invalid workflow at that ref / expression
error), not a step failure. Different root cause, different run, needs its own review at the ref it
ran on.

## 6. What the corpus should say

`meta.json`: `verdict` GREEN_VERIFIED → **MASKED**; `verdict_note` carries the run id, the failing
check with its measured value, and the PR. `claimed_by` ← `hermes-deepseek-flash`.

Do not read this as "the pick data is fine": 89.62% missing provenance is the largest measured
data-quality gap found in this review pass, and it is now visible instead of labelled green.
