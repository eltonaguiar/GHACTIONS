# Review: audit3-health

**Verdict:** REAL_DEFECT

**Evidence Run:** 48236393029

**Scan Summary:**
- Scanned log for `##[error]`, `traceback`, `exception`, `denied` patterns
- Found multiple `##[error]` markers related to ledger operations:
  - Line 250-251: `except Exception as exc; print(f"::error title=audit3-health::ledger unreadable: {exc}")`
  - Line 255: `print("::error title=audit3-health::ledger has no class rows")`
  - Line 285: `print("::error title=audit3-health::ledger has no generated_at")`
  - Line 291: `print("::error title=audit3-health::ledger older than 24h")`
- These errors indicate the health check workflow encountered issues reading/validating the ledger data

**Defects:** 
- REAL_DEFECT: Multiple ledger-related errors indicating the health check cannot properly validate the ledger state. Issues include: unreadable ledger, missing class rows, missing generated_at timestamp, and ledger older than 24 hours. These are concrete failures in the workflow's core validation logic.

**Verdict Rationale:**
The audit3-health run (48236393029) contains multiple `##[error]` markers all related to ledger validation failures. The workflow's core purpose is to check the health/state of a ledger, but it encountered 4 distinct error conditions that prevent it from completing its intended function. These are real defects in the workflow's logic/data, not false positives. Verdict: REAL_DEFECT.