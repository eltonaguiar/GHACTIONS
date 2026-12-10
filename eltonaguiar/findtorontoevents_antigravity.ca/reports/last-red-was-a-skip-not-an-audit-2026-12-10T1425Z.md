# The last RED was green because it skips its own audit — 3 "successes" were 3 skips

**Measured 2026-12-10T14:25Z** from the archived log of run `48543376436` (42,407 B, in `runs/quant-auditor-fast-pr/logs/`).

## What a run actually does

Two real validation steps pass:

```
charter_floors.yaml schema_version = v1.2
output schema OK: Quant performance auditor output (v1.2)
```

Then it hits a `command -v claude` guard that fails on hosted runners:

```
##[notice]claude CLI not available in runner — skipping auditor invocation. Validation steps still ran.
verdict: INSUFFICIENT_DATA | claims: 0 | warnings: 0
##[warning]quant-auditor-fast verdict: INSUFFICIENT_DATA — see comment
```

The step writes a stub `result.json` with `verdict: INSUFFICIENT_DATA`, and the job exits 0 because **only `REJECT` is fatal**.

## Why the verdict changes — and what does not

- **BY_DESIGN**, not RED: the green is honest and loud. It emits a `::notice::` naming the reason and a `::warning::` with the verdict. Nothing is hidden.
- **But the green carries no audit evidence.** The auditor never runs in CI. Any reader treating this row as "the quant auditor is passing" is reading a skip.

That also corrects my own earlier line: I wrote that three consecutive successes (`48543376436`, `48497131696`, `48496218503`) showed the workflow had recovered. **Three successes are three skips.** The distinction between "the gate passed" and "the gate did its job" is exactly the one this corpus exists to keep.

## What would make it real

The `claude` CLI must exist on the runner — an install step, or a different invocation path for the auditor. That is an owner decision about what CI is allowed to install, not a corpus edit, and it is recorded here rather than guessed at.

## Corpus state after this change

| verdict | count |
|---|---|
| RED | **0** |
| SILENT_FAILURE | 2 (`alpha-engine-live`, `worldclass-pipeline`) |
| COST_DEFECT | 1 (`audit-dashboard`) |
| BY_DESIGN | 57 |
| GREEN_VERIFIED | 399 |
| PROVISIONAL_GREEN | 1 |
| NEVER_RAN | 1 |

**Zero RED is not zero defects.** It means every red row has been explained: two were zero-job burst runs, one was a working guard reporting 4.49 GB of duplicate blobs, one protects nothing by its own file's admission, and this one skips its audit loudly. The remaining real work sits in SILENT_FAILURE (2) and COST_DEFECT (1).
