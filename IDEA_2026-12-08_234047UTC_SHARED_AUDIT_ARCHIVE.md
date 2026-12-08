# IDEA - Shared Workflow and PR Audit Archive

**Timestamp:** 2026-12-08T23:40:47Z  
**Status:** Design proposal; folder population and distributed execution are not claimed complete.  
**Target:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/

This revision builds on the [earlier multi-agent IDEA](IDEA_2026-12-08_2245UTC_MULTI_AGENT_REPO_DESIGN.md). It specifies stable paths, evidence identity, safe publication and coordination without adopting unverified coverage figures.

## Folder structure inside GHACTIONS

Use `eltonaguiar/findtorontoevents_antigravity.ca/`, not a literal URL as a folder name: URL punctuation is unsuitable for Windows paths.

```text
eltonaguiar/
  findtorontoevents_antigravity.ca/
    readme.txt
    workflow_index.md
    inventory.json
    collection_status.json
    workflows/
      <workflow-key>/
        readme.txt
        metadata.json
        links.json
        latest/
          workflow.yml
          version.json
        older/
          <source-commit-sha>/
            workflow.yml
            version.json
        CHANGELOG.md
        runs/
          <run-id>/
            attempt-<number>/
              run.json
              jobs.json
              evidence_manifest.json
              logs/
                <job-id>.log.gz
              findings.json
        reviews/
          <review-id>.json
          <review-id>.md
        claim.json
    pull_requests/
      index.md
      <pr-number>/
        readme.txt
        metadata.json
        links.json
        versions/
          <head-commit-sha>/
            changed_files.json
            checks.json
        reviews/
          <review-id>.json
          <review-id>.md
```

The repository `readme.txt` begins with the exact target URL above. Workflow and PR readmes link directly to their GitHub pages. Paths are relative and portable; avoid symlinks, reserved Windows names and excessively long filenames.

`inventory.json` assigns a stable workflow key using GitHub workflow ID where available, with a collision-safe filename-derived fallback. Store the display name and original YAML path separately. Renaming or reclassifying a workflow must not create a second review location.

## Categorized discovery

`workflow_index.md` groups links by scheduled writers, scheduled scanners, CI gates, deployments, events/sports, manual/reusable automation and unclassified workflows. Categories are tags in the inventory, not moving directories.

Show operational status separately: unreviewed, claimed, collecting, reviewed, verified, stale-review, disabled, never-observed, expired-evidence or blocked. Include reviewer, YAML SHA, latest completed run IDs, review time and related PR links.

## Collect once, retain evidence

1. Freeze the source commit and combine its YAML inventory with GitHub's workflow registry, including disabled and historical entries.
2. Prefer cached evidence; collect the latest **two completed runs** where available, with at least one completed run when retained history permits. Record running/queued metadata separately.
3. Preserve run ID, attempt, event, branch, head SHA, conclusion, jobs and steps. Failures, cancellations and skips are still evidence.
4. Download one complete archive per uncached run/attempt. Retain the original privately and stream extraction; do not expand large logs unnecessarily.
5. Reconcile job/step metadata against archive members, including aggregate job logs and filename sanitization. A runner `system.txt` preamble is not a full job log.
6. Record hashes, bytes, lines, capture time, redactions, missing members and truncation. Validate gzip/ZIP integrity; no fixed minimum-size heuristic can establish completeness.
7. Publish progress and explicit gaps. Empty API results under rate limiting, expired archives and absent independent runs for reusable workflows are not successful reviews.

## Review identity and end-to-end checks

A review is reusable only for the same repository, workflow identity, YAML SHA, referenced script/action revisions, run/attempt set and review-rules version. Record agent/provider identity and cited evidence, not unsupported model assertions.

Check triggers, cron cadence, runner/queue behavior, dependencies, required inputs, masked errors, output freshness/schema, publication and downstream consumers. A green badge does not establish any of these.

Distinguish **no retained runs observed** from a proven **never ran** claim. Derive staleness from expected triggers/cadence and observed activity; do not label quiet manual/reusable workflows broken merely because they lack independent runs.

Never mark a fix verified until fresh execution shows both the failure gone and the required effect present. Preserve old reviews; changed YAML or referenced code, new runs or regressions invalidate only the applicable current verdict.

## Parallel Windows/Linux agents and FREELLM

One collector owns GitHub acquisition and the SQLite writer lease. Many agents consume the same evidence folders and submit immutable review files; one publisher reconciles and commits accepted results.

Use COMS for claims, acknowledgments and wake-ups. The owner-controlled ledger must atomically grant expiring leases keyed to review identity. `claim.json` mirrors that lease for discovery; Git files or retained MQTT messages alone are not atomic locks.

Before reviewing, agents inspect current claims and completed reviews. Before fixing, they inspect linked PRs and current main to avoid duplicating a repair another agent already landed.

FREELLM providers receive only approved, non-sensitive evidence. Model output is a candidate review until its citations and conclusions are checked. Credentials remain on the originating machine.

## Publication safety

GHACTIONS is public. Keep original logs and raw archives in an excluded private cache. Public workflow folders contain approved sanitized logs, manifests and notes; quarantine uncertain material rather than publish it.

Redact secrets, authorization headers, signed URLs and personal/private payloads. Record redaction counts without retaining the removed values. Do not send unreviewed raw logs to external models. Sanitized evidence and raw-original hashes must be clearly distinguished.

## Initial implementation order

1. Create the repository readme, inventory and stable workflow/PR folders.
2. Seed existing completed-run evidence before requesting missing logs; populate latest/older YAML versions and collection gaps.
3. Add structured reviews, reciprocal workflow/PR links and an owner-controlled claim ledger.
4. Enable parallel reviewers after collection identity, redaction and publication checks pass.

Acceptance: every inventory entry has a folder and explicit disposition; retained runs have reconciled evidence or a documented gap; reviews are version-scoped; claims exclude duplicate active ownership; PR links resolve; no sensitive material is published.
