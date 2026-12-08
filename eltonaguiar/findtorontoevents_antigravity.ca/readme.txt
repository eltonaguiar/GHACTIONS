eltonaguiar/findtorontoevents_antigravity.ca
============================================

Repo under review : https://github.com/eltonaguiar/findtorontoevents_antigravity.ca
Corpus repo       : https://github.com/eltonaguiar/GHACTIONS
Design            : DESIGN.md (read this first)
Index             : INDEX.md (human) / INDEX.json (machine)
Captured          : 2026-12-08T23:47:47Z
Workflows        : 438 in register, 457 folders (19 orphan: no register row) (25 dispatch, 5 main, 82 residue, 345 scheduled)

WHAT THIS FOLDER IS
One folder per workflow, holding the evidence needed to decide whether it works:
  WORKFLOWS/<slug>/meta.json            static facts + last completed run + verdict
  WORKFLOWS/<slug>/latest/              run json, redacted log, workflow.yml, REVIEW.md
  WORKFLOWS/<slug>/older/               previous run (.zst) + CHANGELOG.md
  WORKFLOWS/<slug>/ISSUES.md            defects, PR links, fix status
  PRS/PR-<n>/                           meta, body, checks, review for each pull request
  CLAIMS/<slug>.json                    who is working on it right now (lease)
  _state/                               api budget, coverage counters, event log
  _templates/                           the forms a review and a claim must fill

HOW TO WORK IN IT (agents)
1. Read INDEX.md, pick a workflow in your shard (meta.json .shard).
2. Create CLAIMS/<slug>.json (copy _templates/CLAIM.json). Refresh heartbeat_at while
   you work; lease is 45 minutes. If the claim is stale you may take it over - record
   taken_over_from.
3. COLLECTOR: pull the latest completed run (+1 older max), write latest/ and older/,
   log redaction FIRST (see DESIGN.md §5). Skip if latest/run-<id>.log already exists and
   meta.json file_sha matches - do not re-spend quota.
4. REVIEWER: apply the verdict rubric in DESIGN.md §4 to the artifacts (no API needed),
   write latest/REVIEW.md, set verdict in meta.json, release the claim.
5. Commit with the slug in the message. Push. Conflicts mean another agent got there
   first - pull and re-read, never force.

RULES THAT ARE NOT NEGOTIABLE
* GHACTIONS is PUBLIC. Never commit a raw log. Redact known secrets, strip token@ / key=
  / Bearer / password=, then run gitleaks on the staged files and refuse the commit on a
  finding. A log you cannot redact confidently is stored as hash + summary only.
* A verdict must cite a run id and a log line. An LLM may draft prose, never a verdict.
* One collector per cycle owns the API quota; everyone else reads these artifacts.
* latest/ holds exactly one completed run; the previous one goes to older/ (compressed).

Current coverage: 420 GREEN_VERIFIED, 10 RED, 7 COST_DEFECT, 7 GREEN, 4 BY_DESIGN, 4 NO-DATA, 2 DISABLED, 2 SKIPPED, 1 SILENT_FAILURE (from INDEX.json, 438 register rows).
See _state/coverage.json - the corpus is done when every RED/SILENT_FAILURE has a fix PR
or an accepted-risk note.
