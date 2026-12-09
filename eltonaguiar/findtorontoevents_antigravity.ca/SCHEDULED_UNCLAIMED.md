# Scheduled-unclaimed — index

**Authoritative source = the Google Sheet** `19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMoM`, tab `GH ACtions`.

To get the exact scheduled-unclaimed set, filter in the sheet:
- **Column B (Category) == `scheduled`**
- **Column H (Status2) == `UNCLAIMED`**

- Column **A = workflow slug** — use THIS as the slug for CLAIMS/<slug>.json.
- Column **D = Quadrant** (Q1–Q4) — **NOT a slug**. (An earlier version of this file wrongly listed column D; disregard it.)

Counts are live; re-filter each pass (scheduled-unclaimed was ~297 at last check). Priority = scheduled first.
Per-row write method + claim rules: see `SHEET_WRITE_GUIDANCE.md` and `AGENTS_PROCEED_PROMPT.md`.
