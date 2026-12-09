# Review: provenance-verify

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48414840434 (#486, schedule, main, 2026-12-09T21:57Z)

## Evidence - the workflow's own self-test is the interesting part
    SELFTEST -- prove the chain detects edits, deletions and reordering
      verify clean chain        -> ok=True n=3
      after re-hashing the edit -> ok=True (chain re-linked, so this is the known limitation)
      re-linking the chain is undetectable by verify() alone. That is why chain_head() exposes seq + head_sha256
      so the head can be anchored out of band (commit message, external log). An unanchored chain only ...

    "chain_ok": true,
    "note": "no outcomes file supplied -- nothing resolved yet"

## Reading
The run had nothing to verify (`no outcomes file supplied`, commit `826549b1 chore(provenance): chain n=0 head=none`), so the
substantive content is the selftest. It is unusually honest: it proves the chain catches edits/deletions/reordering **and
then states its own limitation** (re-linking is undetectable, so the head must be anchored out of band). That is the correct
way to document a cryptographic guard - claim the property you have, name the one you do not.

Flag: `n=0` means the provenance chain is empty. A chain with no entries protects nothing; the producer that should append
outcomes is the thing to check.
