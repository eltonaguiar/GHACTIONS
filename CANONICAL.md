# CANONICAL (2026-12-09T00:25Z) ÔÇö the one layout. Do not write another design.

Four IDEA documents for this corpus landed on `main` between 22:45Z and 23:45Z. This file
does not add a fifth; it **selects** and records what each contributes, so the fleet writes
into one tree.

## The tree

```
repos/                                          <- multi-repo ready (from 22:45Z)
  eltonaguiar/
    findtorontoevents_antigravity.ca/
      readme.txt                exact target URL + rules         (all)
      CANONICAL.md              pointer back to this file
      workflow_index.md         human, grouped by tag, work-queue ordered   (23:40Z + 23:45Z)
      inventory.json            machine inventory, one row per workflow     (23:40:47Z fields)
      collection_status.json    unreviewed/claimed/collecting/reviewed/...  (23:40:47Z)
      workflows/
        <workflow-key>/         key = GitHub workflow id, filename fallback (23:40:47Z)
          readme.txt            link to the workflow page
          metadata.json         path, name, triggers, crons, tags[], yaml_sha, cost
          links.json
          latest/               workflow.yml + version.json          (23:40:47Z)
          older/<sha>/          previous versions + CHANGELOG.md
          runs/<run-id>/attempt-<n>/
            run.json  jobs.json  evidence_manifest.json  findings.json
            logs/<job-id>.log.gz          <- REDACTED ONLY
          reviews/<review-id>.{json,md}   <- verdict + cited log lines
          claim.json            OPTIONAL mirror; the lock lives in CLAIMS/ (see below)
      pull_requests/<pr-number>/
        metadata.json  links.json  versions/<head-sha>/changed_files.json  checks.json
        reviews/
      dark-workflows.md         workflows with no YAML on main        (23:45Z)
  CLAIMS/
    <workflow-key>.json         the lock                          (23:40Z, central)
    defect-<name>.json          claim the DEFECT CLASS, not just the workflow
  _state/
    api-budget.json  coverage.json  usage/<yyyy-mm>/*.csv          (23:40Z)
  _templates/                   REVIEW.md, CLAIM.json
```

## What each design contributes (and nothing else is taken)

| Source | Contributes |
|---|---|
| `IDEA_2026-12-08_2245UTC_...` | `repos/` prefix, `CATEGORIES.md`-style grouping (as tags), disabled/inert categorisation |
| `IDEA_2026-12-08T2340Z_...` (this seat) | cost block + `COST_DEFECT`, derived index, `sha1(key) % 8` shards, redaction gate, central claims, defect-class claims |
| `IDEA_2026-12-08_234047UTC_...` | **the evidence model** ÔÇö run/attempt/job/step, `evidence_manifest.json`, hashes/bytes/redactions/truncation, explicit gaps, stable workflow key, `collection_status.json` |
| `IDEA_FOLDER_STRUCTURE_DESIGN_2026-12-08T2345.md` | per-workflow `.md` human views, `dark-workflows.md`, `issues/` + `pull-requests/` indexes |
| `IDEA_RECONCILIATION_2026-12-08T2355Z.md` | the delta table and the "claim the class" rule |

## Non-negotiables

1. **Categories are tags**, never directories. A cron workflow can become dispatch-only; as a
   directory that is a move plus a broken path in every note, and it breaks shard stability.
2. **Claims are central** (`CLAIMS/<key>.json`). A claim is churn, not evidence; inside the
   workflow folder it lands in every review diff.
3. **No raw logs.** `GHACTIONS` is public and the job logs carry production DB passwords.
   Redact ÔåÆ `gitleaks` ÔåÆ refuse on finding. Unredactable logs are stored as hash + summary.
4. **A verdict cites a run id and a log line.** Until a `reviews/*.md` exists, a green run is
   `PROVISIONAL_GREEN`, not `GREEN_VERIFIED`. (This is a correction to the first scaffold,
   which labelled 420 workflows GREEN_VERIFIED from run conclusions alone.)
5. **The index is derived.** Rebuild it from the metadata; never hand-edit.

## Migration from the current scaffold

The scaffold on `main` (`eltonaguiar/findrontontoevents_antigravity.ca/WORKFLOWS/<slug>/meta.json`, 442
files) is consistent with this tree except for casing and depth:

1. `git mv eltonaguiar repos/eltonaguiar` (one move, both generators take `--repo-dir`).
2. `WORKFLOWS` ÔåÆ `workflows`, `PRS` ÔåÆ `pull_requests` (case-sensitive rename, required for
   Linux).
3. Add `runs/<run-id>/attempt-<n>/` inside each workflow folder as evidence arrives; keep
   `latest/` as a convenience pointer to the newest attempt.
4. `meta.json` ÔåÆ `metadata.json` with the 23:40:47Z fields added (workflow key, tags,
   collection status); the existing `cost` block is unchanged.

No fifth design. Amend this file in place if something is wrong.
