# cross-db-audit — SILENT_FAILURE

**Run:** 48285387294 (2026-12-09T10:51Z, conclusion: success)
**Verdict:** SILENT_FAILURE — the audit finds a large cross-DB inconsistency and exits green.

## What the corpus said, and why it no longer applies

The recorded mechanism was: *green runs log 'WARNING No strategy column' matched=0
orphaned_live=1065; audit JSON 404 on main (artifact only)*. (An earlier draft of this review said
"10" — it had read a truncated table cell as a whole number. The note says 1065.) That string is gone — `No strategy column` and `matched=0` both appear **0
times** in this run, and there are no WARNING lines at all. The 10:51 batch (`35e5095d`, which
also edited `tools/cross_db_consistency.py`) fixed the column-matching defect. Re-checking a
corpus verdict is not the same as trusting its note.

## What the run says now

```
INFO Cross-DB audit written: /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/.../cross_db_consistency.json
INFO Cross-DB audit done. Orphaned live strategies: 668
```

**668 orphaned live strategies**, reported at INFO, and the job succeeds. The corpus recorded
1065, so the count has roughly halved — a real improvement, not a fix: the audit still reports the
number and still exits 0. The note's second clause also still applies: the audit JSON is written to a
runner path and is 404 on main, so the artefact behind that number is not retained. Either way the audit exists to surface exactly this and it does not
fail, warn on a threshold, or annotate the run.

## What the next run must show

Either a count that is bounded (with the bound stated and enforced), or a red/annotated step when
the count exceeds it. A consistency audit whose output is `orphaned: 668` on a green run is a
report, not a gate.

## Caveat

"Orphaned" is defined in `tools/cross_db_consistency.py`; this review does not restate that
definition, and the count's meaning depends on it. 668 is evidence of a large unmatched population,
not proof that 668 strategies are broken.
