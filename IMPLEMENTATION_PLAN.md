# Implementation Plan: Defect-Class Claims (CLAIMS/defect-<name>.json)

## 1. JSON Schema for `CLAIMS/defect-<name>.json`

The defect-class claim file lives at the repo root, **outside** any workflow folder. It follows the same lease/heartbeat pattern as per-workflow claims but tracks a shared defect class across multiple workflows.

**File path:** `CLAIMS/defect-<name>.json` (e.g. `CLAIMS/defect-duplicate_push.json`)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "gha-defect-claim/v1",
  "type": "object",
  "required": ["defect_id", "class", "description", "first_seen", "workflows_affected", "fixes_shipped", "status"],
  "properties": {
    "defect_id": {
      "type": "string",
      "description": "Short, unique identifier for the defect class (kebab-case, no spaces)."
    },
    "class": {
      "type": "string",
      "description": "Human-readable class name describing the bug category."
    },
    "description": {
      "type": "string",
      "description": "Detailed description of the defect, its symptoms, and impact."
    },
    "first_seen": {
      "type": "string",
      "format": "date-time",
      "description": "ISO-8601 timestamp when the defect was first observed."
    },
    "workflows_affected": {
      "type": "array",
      "items": { "type": "string" },
      "description": "List of workflow slugs (e.g. eltonaguiar/findtorontoevents_antigravity.ca/.github/workflows/xxx.yml) that are impacted by this defect class."
    },
    "fixes_shipped": {
      "type": "array",
      "items": { "type": "string" },
      "description": "Git SHA(s) of the commit on `main` that fixed this defect class, or PR numbers that landed the fix."
    },
    "status": {
      "type": "string",
      "enum": ["claimed", "in_progress", "fixed", "superseded"],
      "description": "Current state of the defect class claim."
    },
    "heartbeat_at": {
      "type": "string",
      "format": "date-time",
      "description": "ISO-8601 timestamp refreshed at least every 15 minutes while status is claimed/in_progress."
    },
    "claimed_by": {
      "type": "string",
      "description": "Agent/workflow identifier who claimed this defect class."
    },
    "taken_over_from": {
      "type": "string",
      "description": "If the claim was taken over, the previous claimant's defect_id."
    }
  },
  "additionalProperties": false
}
```

**Example** (for the duplicate-PR defect class observed in this session):

```json
{
  "defect_id": "duplicate-defect",
  "class": "duplicate-defect",
  "description": "PRs opened with a fix that already exists on main; root cause is shared defect across workflows, not workflow-specific.",
  "first_seen": "2026-12-08T22:00:00Z",
  "workflows_affected": [
    "eltonaguiar/findtorontoevents_antigravity.ca/.github/workflows/gha-stale-workflows-audit.yml",
    "eltonaguiar/findtorontoevents_antigravity.ca/.github/workflows/regime-terminal.yml",
    "eltonaguiar/findtorontoevents_antigravity.ca/.github/workflows/statistical_validation.yml"
  ],
  "fixes_shipped": ["a1b2c3d4", "e5f6g7h8"],
  "status": "claimed",
  "heartbeat_at": "2026-12-09T12:00:00Z",
  "claimed_by": "reviewer-agent",
  "taken_over_from": null
}
```

---

## 2. Pre-PR Gate: Script that Greps `main` + `CLAIMS/` Before Opening

A lightweight shell/Python script runs as a **pre-PR gate** (e.g. in a `before_pr_check.sh` hook or as a GitHub Action triggered on `pull_request`).

**Script location:** `tools/pre_pr_gate/defect_class_check.py`

**What it does:**

1. Accepts as input: `defect_id` (e.g. `duplicate-defect`) and optional `workflow_slug`.
2. **Grep `main`** for the defect pattern: runs `git show main:<workflow> 2>/dev/null || true` and searches the combined YAML of main's workflows for keywords matching the defect class (e.g. `duplicate`, `dup`, or a user-supplied tag).
3. **Grep `CLAIMS/`**: checks if `CLAIMS/defect-<defect_id>.json` exists and has `status: claimed` or `status: fixed`.
4. **Outputs one of:**
   - `BLOCKED: defect class already claimed on main — see CLAIMS/defect-<id>.json`
   - `BLOCKED: same fix already on main (no claim file yet) — verify`
   - `CLEAR: no duplicate found; safe to proceed`

**Pseudo-code:**

```python
#!/usr/bin/env python3
import sys, subprocess, json, os, re

defect_id = sys.argv[1]    # e.g. duplicate-defect
workflow = sys.argv[2]     # optional

# 1. Check CLAIMS/defect-<defect_id>.json
claim_path = f"CLAIMS/defect-{defect_id}.json"
if os.path.exists(claim_path):
    with open(claim_path) as f:
        claim = json.load(f)
    if claim["status"] == "fixed":
        print(f"CLEAR: defect {defect_id} already fixed on main (SHA: {claim['fixes_shipped']})")
        sys.exit(0)
    else:
        print(f"BLOCKED: defect class {defect_id} already claimed (status={claim['status']}) — see {claim_path}")
        sys.exit(1)

# 2. Grep main workflows for the defect pattern
# Collect all workflow YAMLs on main
result = subprocess.run(["git", "ls-tree", "-r", "main:."], capture_output=True, text=True)
items = result.stdout.strip().split("\\n")
yaml_files = [it for it in items if it.endswith(".yml") or it.endswith(".yaml")]

found_on_main = []
for f in yaml_files:
    # cat the file from main
    cat = subprocess.run(["git", "show", f"main:{f}"], capture_output=True, text=True)
    if "duplicate" in cat.stdout.lower() or "dup" in cat.stdout.lower():
        found_on_main.append(f)

if found_on_main:
    print(f"BLOCKED: same or similar defect found on main in: {', '.join(found_on_main)}")
    sys.exit(1)

# 3. No duplicate found
print("CLEAR: no duplicate defect found on main or in CLAIMS/")
sys.exit(0)
```

**Wiring into CI:** Add as a GitHub Action `defect-class-check.yml` in `.github/workflows/` that runs on `pull_request` and fails the workflow if the gate blocks.

---

## 3. Retroactive Dedup of the 9 Historical Examples

The 9 PRs closed because `main` already had the fix:

| PR #   | Inferred defect class                                    | Notes                                                                    |
|--------|----------------------------------------------------------|-------------------------------------------------------------------------|
| #1657  | duplicate-defect (hardcoded keys)                        | `scrub hardcoded keys` (from dark-workflows.md index)                  |
| #1699  | duplicate-defect (regime terminal)                       | regime-scan related                                                    |
| #1705  | duplicate-defect (statistical validation)                | statistical-validation related                                         |
| #1661  | duplicate-defect (genome runtime)                        | overlaps Genome runtime change                                          |
| #1667  | duplicate-defect                                         |                                                                         |
| #1722  | duplicate-defect                                         |                                                                         |
| #1702  | duplicate-defect                                         |                                                                         |
| #1692  | duplicate-defect                                         |                                                                         |
| #1694  | duplicate-defect                                         |                                                                         |

**Proof-of-concept steps:**

1. Create `CLAIMS/duplicate-defect.json` with `defect_id: "duplicate-defect"`, listing the workflows affected (inferred from the PRs' workflow ownership).
2. Run the `defect_class_check.py` script against each of the 9 PRs' head branches — the script should detect that `main` already contains the fix and block/alert.
3. For each PR, annotate the PR review or `reviews/` directory with a reference to `CLAIMS/duplicate-defect.json`, noting that the PR was a dup of the main-defect.

*Retroactive dedup metadata* (to be stored alongside each PR in `pull_requests/<nr>/`):

```json
{
  "defect_class": "duplicate-defect",
  "claimed_in": "CLAIMS/duplicate-defect.json",
  "main_sha_when_pr_opened": "<sha>",
  "fix_on_main_sha": "<sha>",
  "deduped_at": "2026-12-09T12:34:56Z"
}
```

---

## 4. Checker Location and CI / Review Protocol Wiring

**Checker:** `tools/pre_pr_gate/defect_class_check.py` (see Section 2).

**How it's wired:**

1. **GitHub Action** `.github/workflows/defect-class-gate.yml`:
   - Triggers on `pull_request` and `push` to `main`.
   - Runs the Python script with the defect ID derived from the PR title/labels.
   - If the script exits non-zero, the Action posts a comment on the PR and fails the check.

2. **Review Protocol** (per `GHA_REVIEW_PROTOCOL.md` and `REVIEW_CYCLE_2026-12-08.md`):
   - Before opening a PR, the reviewer must run the defect-class gate.
   - If the gate blocks, the reviewer either:
     a. References the existing `CLAIMS/defect-<name>.json` and closes the PR as a duplicate, **or**
     b. Creates a new `CLAIMS/defect-<name>.json` claim if one does not exist, then proceeds.
   - The `reviews/<pr-number>.md` verdict must cite the `CLAIMS/defect-<name>.json` if the PR is a dup of an existing fix on main.

3. **CI Integration**:
   - The check job is labeled `defect-class-gate` in the status matrix.
   - Failing the gate does **not** block merging of security-critical fixes, but it must be addressed in the PR description (linking to the claim).

4. **Future**: When `collection_status.json` evolves to include `reviewed/claimed` states, the defect-class claim will roll up into the same lifecycle (stale after 45 min, taken over, done = fixed).