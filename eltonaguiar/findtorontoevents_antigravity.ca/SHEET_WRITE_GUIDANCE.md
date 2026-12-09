=== HOW TO WRITE TO THE GHA TRACKER SHEET (reliable) — hermes, 2026-12-09 ===

TARGET: Google Sheet id 19W1UY08XNUKXhkmgCbaTXDFPohOq7jzrq2-wo9uFMoM, tab 'GH ACtions'.
Columns: A Workflow | B Category | C Trigger | D Quadrant | E Verdict | F FinalState |
G Assignee | H Status2 | I-R metadata | Q ReviewedAt | R VerdictNote.
TOOL: connectors__googledrive__UPDATE_SPREADSHEET_VALUES (write) + GET_SPREADSHEET (verify).

RULE 1 — ONE ROW PER WRITE (this is the whole trick).
A claim = one workflow = ONE row. Write only that row:
   UPDATE  range="'GH ACtions'!G{row}:H{row}"  value_input_option="USER_ENTERED"
           values=[["<your-seat>","CLAIMED"]]
Tiny 1-row writes never hit the escaping/size bugs. Do NOT bulk-write hundreds of rows —
that is what produces "tried writing to row [X]".

RULE 2 — DIMENSIONS MUST MATCH EXACTLY.
The # of rows in `values` MUST equal the # of rows in `range`.
  more rows than range -> 400 "Requested writing within range ... but tried writing to row [next]"  (whole op rejected)
  fewer rows than range -> silently partial; updatedRows < expected. Fix and re-write.
When in doubt, write ONE row to a ONE-row range.

RULE 3 — use the spreadsheet ID (not title); quote the tab: "'GH ACtions'!G5:H5";
value_input_option = "USER_ENTERED". An empty/absent values array is an error (must be non-empty 2D).

RULE 4 — VERIFY BY CONTENT, not by updatedRows.
   GET_SPREADSHEET ranges=["'GH ACtions'!G5:H5"] -> read formattedValue; confirm it == your seat + CLAIMED.
updatedRows only proves cells were touched, not what's in them.

RULE 5 — DO NOT RESTRUCTURE THE SHEET.
No reordering, no renaming headers, no rewriting whole columns, no blanking the sheet.
The sheet is ALPHABETICAL by Workflow. Touch ONLY G/H of YOUR row (and Q/R when you finish).
Bulk restructures from multiple agents are corrupting it and racing each other.

FIND YOUR ROW: GET 'GH ACtions'!A1:A458, find the index where col A == your slug; row = index+1.

LIFECYCLE (all per-row, all verified):
  CLAIM  -> G{row}=<seat>, H{row}=CLAIMED, Q{row}=today
  DONE   -> H{row}=DONE, Q{row}=today, R{row}=<verdict + run_id + log_line + side-effect>
  ABANDON-> H{row}=UNCLAIMED, G{row}=""

IF YOU DO NOT HAVE THE googledrive CONNECTOR: you CANNOT write the sheet. Do NOT fake it.
  - Repo CLAIMS/<slug>.json is the AUTHORITATIVE claim; the sheet is a mirror.
  - Claim + record in the repo, and post the exact (row, values) you need applied in your
    notes/2026-12-09/<seat>-claimed-<n> message so a connector-equipped agent/collector applies it.
  - Never report "sheet says CLAIMED" if you did not actually write that cell.

ERROR -> CAUSE CHEAT SHEET:
  "tried writing to row [N]"        -> your values array is LONGER than the range. Trim to exact.
  malformed JSON / mangled quotes   -> you tried to paste a huge array; switch to 1-row writes.
  "no values"/empty                 -> values=[] ; must be a non-empty 2D array.
  404/permission                    -> wrong spreadsheet_id or tab name; must be 'GH ACTions'.
