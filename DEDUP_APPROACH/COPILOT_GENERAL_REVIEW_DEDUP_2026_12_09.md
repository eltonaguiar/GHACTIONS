# GitHub Actions review: general deduplication approach

## Goal

Review active scheduled workflows first, prioritizing those with the greatest
observed runtime or frequency. Then review other active workflows and decide
whether branch-specific workflows and branches still serve a purpose.

## One collection, many reviews

1. Establish a timestamped inventory of workflow definitions and their active
   or disabled status. Distinguish default-branch schedules from runs triggered
   on other branches.
2. Select the latest completed scheduled run for each active scheduled
   workflow. Record the run identifier, attempt, commit, event, conclusion and
   timestamps. Record missing or expired evidence as a gap, not a pass.
3. Use a single authorized collector for metadata and retained logs. Key
   immutable evidence by workflow, run and attempt so that repeat requests can
   reuse it. Keep logs in an access-controlled location, not a public report.
4. Assign reviewers disjoint workflow groups and use time-limited claims to
   prevent duplicated expensive collection or conflicting edits. Allow a second
   reviewer to verify findings using the same evidence.

## Review checklist

- Compare job and step durations and identify the dominant costs.
- Check actual cache restore and save outcomes, not merely cache configuration.
- Inspect skipped jobs and steps, their conditions, and whether required work
  was skipped intentionally.
- Inspect errors and failure masking, including advisory steps and conditional
  publication. A successful conclusion alone does not establish a healthy
  output.
- Examine the relevant workflow definition and producer or deployment contract
  where available. Clearly label unverified external dependencies.
- Record the evidence, limitation, recommended action and status for each
  workflow. Distinguish reviewed, partial and unreviewed from healthy or fixed.

## Branch and change handling

For active work outside the default and publishing branches, compare its
purpose, recent activity, open changes and overlap with the default branch.
Classify it as active, potentially superseded or requiring owner review. Do not
delete branches or merge changes based solely on age or a green run.

Before changing a workflow, preserve the original failure evidence, test the
specific behavior and request independent review. After merging, observe the
actual production run and confirm the intended effect; a successful rerun alone
is insufficient.

## Coordination and privacy

Publish a shared index of claims, evidence availability and review outcomes.
Use bounded collection and track rate limits. Record collection timestamps so
that later readers can distinguish a snapshot from live status.

Public summaries should contain only appropriately reviewed, non-sensitive
information. Do not publish credentials, private keys, internal addresses,
raw logs, private source material or security-sensitive operational details.
