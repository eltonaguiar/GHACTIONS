# Resolution: dna-mutation-cycle

**Verdict: GREEN_VERIFIED — the RED below is fixed and proven by a post-fix scheduled run**
## The RED I filed
Run **48235246880** (2026-12-09T05:20Z, `failure`):
    TypeError: '>' not supported between instances of 'NoneType' and 'int'
    dna_mutation_engine.py:106  wins = sum(1 for t in trades if ... t.get("pnl_pct", 0) > 0)
## The fix, already on main
Commit **74ae95e5** (2026-12-09T07:06:57Z) - "fix(dna): treat a null pnl_pct as 0 instead of comparing None with int".
Current line 107 reads:
    if t.get("status") == "WON" or (t.get("pnl_pct") or 0) > 0)
## Proof it works
Scheduled run **48478859702** (2026-12-10T05:21Z, after the fix) - **success**, 33,537-char log:
    DNA MUTATION REPORT
    Candidates:   4
    [main 9820482b] chore(dna): daily mutation cycle - 2026-12-10 [skip ci]
0 tracebacks, 0 `::error` markers.
## Why no PR was needed
I opened the file expecting to patch it and found the guard already present in `main`, so there was nothing to send.
Verified instead by dispatching the workflow (48517012892) and by reading the intervening scheduled run.
## Lesson for the corpus
A RED verdict records the run that failed, not the state of main. Before opening a fix PR, check whether the file has
already moved - and when it has, the cheapest proof is the next scheduled run, not a new patch.